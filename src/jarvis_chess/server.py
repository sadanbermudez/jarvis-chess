"""jarvis-chess: an MCP server that lets Jarvis review chess games honestly.

The engine and the rules produce every fact; the language model only narrates them, and any
claim it makes can be checked with check_claims. Tools:
  recent_games      latest games from Lichess or Chess.com (public APIs)
  review_game       full engine review: per-side average centipawn loss, graded mistakes, key moments with facts
  analyse_position  top engine lines plus rule-computed facts for one position
  check_claims      verify a commentator's claims about a position
  my_patterns       where the player's mistakes repeat across all games (from the patterns report)
  drills            the player's own worst mistakes as training positions, with facts for each

my_patterns and drills read the report written by `python -m jarvis_chess.patterns` (path in
CHESS_PATTERNS, default ~/.jarvis-chess/patterns.json); they never run the engine over a game list.
"""
from __future__ import annotations

import argparse
import json
import os
import threading
import time
from pathlib import Path

import chess
from mcp.server.fastmcp import FastMCP

from . import claims as claim_checker
from . import maia
from . import sources
from .analysis import Analyst, facts
from .strategy import strategy

DEFAULT_USER = os.environ.get("CHESS_USERNAME", "dr_namer")
PATTERNS = Path(os.environ.get("CHESS_PATTERNS", Path.home() / ".jarvis-chess" / "patterns.json"))
mcp = FastMCP("jarvis-chess", instructions=(
    "Chess review tools backed by Stockfish and the rules of chess. When you comment on a game, "
    "say only what these tools report: evaluations, best moves, graded mistakes and the listed "
    "facts. Never invent tactics, threats or evaluations. If you want to claim something the tools "
    "did not report, verify it first with check_claims. Speak to a strong player (FIDE Master): "
    "be concrete, name moves in SAN, skip beginner explanations."))
_lock = threading.Lock()
_analyst: Analyst | None = None
_last: list[dict] = []


def analyst() -> Analyst:
    global _analyst
    if _analyst is None:
        _analyst = Analyst()
    return _analyst


def shutdown() -> None:
    """Stop the engine. Must run before interpreter exit: python-chess keeps a non-daemon thread
    for the engine, so an atexit hook would never be reached and the process would hang."""
    global _analyst
    if _analyst is not None:
        _analyst.close()
        _analyst = None


@mcp.tool()
def recent_games(site: str = "lichess", username: str = DEFAULT_USER, count: int = 5) -> str:
    """List the player's most recent games. site: 'lichess' or 'chesscom'. Returns index, players,
    ratings, result, time control, opening and URL; pass the index (or URL or PGN) to review_game."""
    global _last
    games = sources.recent(site, username, max(1, min(count, 20)))
    _last = games
    return json.dumps([{k: v for k, v in g.items() if k != "pgn"} | {"index": i} for i, g in enumerate(games)], indent=1)


@mcp.tool()
def review_game(game: str = "0", seconds_per_move: float = 0.15, key_moments: int = 5) -> str:
    """Engine review of one game. game: an index from the last recent_games call, a game URL from
    it, or a full PGN. Returns per-side average centipawn loss, counts of inaccuracies, mistakes and
    blunders (Lichess winning-chance method), and the key moments with the move played, the
    engine's best move and line, and rule-computed facts about the position before the move."""
    pgn = game
    if game.strip().isdigit():
        if not _last:
            raise ValueError("call recent_games first, or pass a PGN")
        pgn = _last[int(game)]["pgn"]
    elif game.startswith("http"):
        hit = [g for g in _last if g["url"].rstrip("/") == game.rstrip("/")]
        if not hit:
            raise ValueError("URL not in the last recent_games list; call recent_games first")
        pgn = hit[0]["pgn"]
    with _lock:
        r = analyst().review(pgn, max(0.05, min(seconds_per_move, 2.0)), max(1, min(key_moments, 10)))
    r["moves"] = [{k: m[k] for k in ("ply", "side", "played", "best", "eval_after", "grade")} for m in r["moves"]]
    return json.dumps(r, indent=1)


@mcp.tool()
def analyse_position(fen: str, seconds: float = 1.0, lines: int = 3, rating: int = 0) -> str:
    """Engine top lines, rule-computed facts (hanging pieces, pieces that lose material to a capture
    sequence, captures that win because every recapture allows mate, discovered attacks and checks, pins to the king and to more
    valuable pieces, overloaded defenders, checks, mate in one, the mate the opponent threatens, material)
    and the strategic picture (open files, passed, isolated and doubled pawns, outposts, bishop pair,
    king cover, development) for a FEN position. With rating (1100 to 1900) and Maia installed,
    also the moves a human at that rating most likely plays, with the network's probabilities."""
    with _lock:
        r = analyst().position(fen, max(0.1, min(seconds, 10.0)), max(1, min(lines, 5)))
    r["strategy"] = strategy(chess.Board(fen))
    if rating:
        human = maia.human_moves(fen, rating)
        r["human_moves"] = human if human is not None else "Maia is not installed (set MAIA_LC0 and MAIA_NETS)"
    return json.dumps(r, indent=1)


@mcp.tool()
def check_claims(fen: str, claims: list[dict]) -> str:
    """Verify claims about a position before saying them. Each claim is a dict, for example
    {"type":"hanging","square":"e5"}, {"type":"pinned","square":"c6"}, {"type":"mate_in_one","move":"Qh7#"},
    {"type":"best_move","move":"Nf3"}, {"type":"advantage","side":"white"}, {"type":"material","side":"black"},
    {"type":"in_check"}, {"type":"attacked_by_cheaper","square":"d4"},
    {"type":"loses_material","square":"e5"}, {"type":"overloaded","square":"d7"},
    {"type":"discovered_attack","move":"Nc4"}, {"type":"mate_threat","move":"Qxh2#"}. Returns a verdict per claim
    (true, false, or null when it cannot be checked) and the share that held."""
    board = chess.Board(fen)
    with _lock:
        results = claim_checker.check(board, claims, analyst().engine)
    return json.dumps({"results": results, "score": claim_checker.score(results)}, indent=1)


def load_report(path: Path | None = None) -> dict:
    """The patterns report, or a ValueError that tells the model how to make one."""
    path = path or PATTERNS
    if not path.exists():
        raise ValueError(f"no patterns report at {path}. Make one with: python -m jarvis_chess.patterns "
                         f"--user <lichess name> --chesscom <chess.com name> --cache games.json --out {path}")
    report = json.loads(path.read_text(encoding="utf-8"))
    report["age_days"] = round((time.time() - path.stat().st_mtime) / 86400, 1)
    return report


@mcp.tool()
def my_patterns() -> str:
    """Where the player's mistakes repeat across all their Lichess and Chess.com games: errors per 40
    moves by phase and by clock (time trouble or not), counts of each error kind (hung_piece,
    missed_tactic, threw_win, allowed_mate, missed_mate, time_trouble), score and errors per game by
    opening, score by time of day, after a loss and by game number in a session. Stockfish and the
    rules made every number. age_days says how old the report is."""
    r = load_report()
    return json.dumps({k: r.get(k) for k in ("user", "chesscom", "made", "age_days", "nodes_per_position", "summary")}
                      | {"drills_available": len(r.get("drills", []))}, indent=1)


def pick_drills(report: dict, count: int = 5, tag: str | None = None, phase: str | None = None,
                opening: str | None = None) -> list[dict]:
    out = []
    for d in report.get("drills", []):
        if tag and tag not in d["tags"]:
            continue
        if phase and d["phase"] != phase:
            continue
        if opening and opening.lower() not in d["opening"].lower():
            continue
        board = chess.Board(d["fen"])
        out.append({**d, "to_move": "white" if board.turn else "black",
                    "facts": facts(board), "strategy": strategy(board)})
        if len(out) >= count:
            break
    return out


@mcp.tool()
def drills(count: int = 5, tag: str = "", phase: str = "", opening: str = "") -> str:
    """The player's own mistakes as training positions, worst first (not in time trouble, not already
    lost). Optional filters: tag (hung_piece, missed_tactic, threw_win, allowed_mate, missed_mate),
    phase (opening, middlegame, endgame), opening (part of the name). Each drill has the FEN, side to
    move, the move played, the engine's best move and line, the winning chances lost, a link to the
    move, and rule-computed facts and strategy for the position. Show the position and let the player
    find the move before giving the answer."""
    r = load_report()
    return json.dumps(pick_drills(r, max(1, min(count, 20)), tag or None, phase or None, opening or None), indent=1)


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--http", action="store_true", help="serve Streamable HTTP on 127.0.0.1 instead of stdio")
    ap.add_argument("--port", type=int, default=8772)
    a = ap.parse_args()
    try:
        if a.http:
            mcp.settings.host, mcp.settings.port = "127.0.0.1", a.port
            mcp.run("streamable-http")
        else:
            mcp.run()
    finally:
        shutdown()


if __name__ == "__main__":
    main()
