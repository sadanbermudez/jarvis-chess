"""Build a self-contained replay page: each reviewed game on a board, every key moment with the
model's commentary and each of its claims marked true, false or not checkable.

    python scripts/replay_page.py                       # newest eval results, all games
    python scripts/replay_page.py --results evals/results/faithfulness-....json --out replay.html

Positions are computed here with python-chess, so the page has no chess logic, no scripts from the
network and no server: open the HTML file or put it on any static site.
"""
from __future__ import annotations

import argparse
import html
import io
import json
import sys
from pathlib import Path

import chess
import chess.pgn

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "src"))
from jarvis_chess.analysis import facts  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent
FROZEN = ROOT / "evals" / "frozen_set.json"
RESULTS = ROOT / "evals" / "results"


def _header(game: chess.pgn.Game, key: str) -> str:
    return game.headers.get(key, "?")


def build_game(g: dict, rows: list[dict]) -> dict:
    pg = chess.pgn.read_game(io.StringIO(g["pgn"]))
    board = pg.board()
    fens, sans, lasts = [board.fen()], [], [None]
    for mv in pg.mainline_moves():
        sans.append(board.san(mv))
        board.push(mv)
        fens.append(board.fen())
        lasts.append([chess.square_name(mv.from_square), chess.square_name(mv.to_square)])
    review = g["review"]
    per_move = {m["ply"]: m for m in review.get("moves", [])}
    moments = {}
    for km in review.get("key_moments", []):
        ply = int(km["ply"])
        entry = {"ply": ply, "side": km["side"], "played": km["played"], "best": km["best"],
                 "best_line": km.get("best_line", ""), "grade": km.get("grade"),
                 "eval_before": km.get("eval_before"), "eval_after": km.get("eval_after"),
                 "facts": facts(chess.Board(km["fen_before"])), "commentary": {}}
        for r in rows:
            if r["game_id"] == g["game_id"] and int(r["ply"]) == ply:
                entry["commentary"][r["condition"]] = {
                    "text": r.get("commentary") or "",
                    "claims": [{"claim": x["claim"], "verdict": x["verdict"], "why": x["why"]} for x in r["results"]],
                    "other": r.get("other_claims", []),
                    "score": r.get("score", {}),
                }
        moments[ply] = entry
    return {
        "id": g["game_id"], "url": g["url"], "date": g.get("date", ""),
        "white": g.get("white") or _header(pg, "White"), "black": g.get("black") or _header(pg, "Black"),
        "result": g.get("result") or _header(pg, "Result"), "time_control": g.get("time_control", ""),
        "opening": review.get("opening", ""), "fens": fens, "sans": sans, "lasts": lasts,
        "evals": [None] + [per_move.get(i + 1, {}).get("eval_after") for i in range(len(sans))],
        "grades": [None] + [per_move.get(i + 1, {}).get("grade") for i in range(len(sans))],
        "moments": {str(k): v for k, v in sorted(moments.items())},
    }


def build(frozen: dict, results: dict | None) -> dict:
    rows = results["rows"] if results else []
    games = [build_game(g, rows) for g in frozen["games"]]
    meta = {"engine": frozen.get("engine", ""), "frozen_at": frozen.get("frozen_at", "")}
    if results:
        meta.update({"model": results["meta"].get("model", ""), "started": results["meta"].get("started", ""),
                     "summary": results.get("summary", {}),
                     "conditions": results["meta"].get("conditions", [])})
    return {"meta": meta, "games": games}


def render(data: dict) -> str:
    template = (Path(__file__).resolve().parent / "replay_template.html").read_text(encoding="utf-8")
    payload = json.dumps(data, ensure_ascii=False).replace("</", "<\\/")
    title = "Game replay with checked claims"
    return template.replace("__TITLE__", html.escape(title)).replace("__DATA__", payload)


def newest_results() -> Path | None:
    found = sorted(RESULTS.glob("faithfulness-*[0-9].json"))
    return found[-1] if found else None


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--frozen", type=Path, default=FROZEN)
    ap.add_argument("--results", type=Path, default=None, help="eval results JSON (default: newest)")
    ap.add_argument("--no-results", action="store_true", help="board and facts only, no commentary")
    ap.add_argument("--out", type=Path, default=ROOT / "replay.html")
    a = ap.parse_args(argv)
    frozen = json.loads(a.frozen.read_text(encoding="utf-8"))
    res_path = None if a.no_results else (a.results or newest_results())
    results = json.loads(res_path.read_text(encoding="utf-8")) if res_path else None
    a.out.write_text(render(build(frozen, results)), encoding="utf-8")
    print(f"wrote {a.out} ({len(frozen['games'])} games{', claims from ' + res_path.name if res_path else ''})")
    return 0


if __name__ == "__main__":
    sys.exit(main())
