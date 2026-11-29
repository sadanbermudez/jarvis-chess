"""Engine review and machine-checked position facts.

The rule for anything Jarvis says about a position: it comes from here, computed by the rules
(python-chess) or the engine (Stockfish), never from the language model's own reading of the
board. Move quality uses Lichess's published method: convert centipawns to winning chances and
grade the drop in the mover's chances (0.1 inaccuracy, 0.2 mistake, 0.3 blunder).
"""
from __future__ import annotations

import io
import math
import os
import shutil
from pathlib import Path

import chess
import chess.engine
import chess.pgn

VALUES = {chess.PAWN: 1, chess.KNIGHT: 3, chess.BISHOP: 3, chess.ROOK: 5, chess.QUEEN: 9, chess.KING: 0}
NAMES = {chess.PAWN: "pawn", chess.KNIGHT: "knight", chess.BISHOP: "bishop", chess.ROOK: "rook", chess.QUEEN: "queen", chess.KING: "king"}
DEFAULT_ENGINE = r"C:\Users\sadan\tools\stockfish-19\stockfish\stockfish-windows-x86-64-universal.exe"
MATE_CP = 10000


def engine_path() -> str:
    p = os.environ.get("STOCKFISH_PATH") or (DEFAULT_ENGINE if Path(DEFAULT_ENGINE).exists() else shutil.which("stockfish"))
    if not p:
        raise FileNotFoundError("Stockfish not found: set STOCKFISH_PATH")
    return p


def win_chances(cp: int) -> float:
    """Lichess's centipawn to winning-chances curve, in [-1, 1] for the side the score is for."""
    return 2 / (1 + math.exp(-0.00368208 * cp)) - 1


def grade(drop: float) -> str | None:
    if drop >= 0.3:
        return "blunder"
    if drop >= 0.2:
        return "mistake"
    if drop >= 0.1:
        return "inaccuracy"
    return None


ACPL_CAP = 1000          # Lichess caps evaluations at +-1000 cp for average centipawn loss, so a mate counts as 1000


def acpl_cap(cp: int) -> int:
    return max(-ACPL_CAP, min(ACPL_CAP, cp))


def cp_white(score: chess.engine.PovScore) -> int:
    return score.white().score(mate_score=MATE_CP)


def describe_score(score: chess.engine.PovScore) -> str:
    w = score.white()
    if w.is_mate():
        m = w.mate()
        return f"White mates in {m}" if m > 0 else f"Black mates in {-m}"
    return f"{w.score() / 100:+.2f}"


def _can_capture(board: chess.Board, frm: int, sq: int) -> bool:
    """Could the piece on frm take on sq, ignoring whose turn it is? Absolutely pinned pieces may
    only capture along the pin line, and a king may not capture into an attacked square."""
    piece = board.piece_at(frm)
    if board.is_pinned(piece.color, frm) and sq not in board.pin(piece.color, frm):
        return False
    if piece.piece_type == chess.KING:
        b = board.copy(stack=False)
        b.remove_piece_at(frm)
        b.set_piece_at(sq, piece)
        return not b.attackers(not piece.color, sq)
    return True


def _ep_capturers(board: chess.Board, sq: int) -> list[int]:
    """Squares of pawns that can legally take the pawn on sq en passant right now."""
    if board.ep_square is None or board.piece_type_at(sq) != chess.PAWN:
        return []
    behind = sq + (-8 if board.color_at(sq) == chess.WHITE else 8)
    if behind != board.ep_square:
        return []
    return [m.from_square for m in board.legal_moves if board.is_en_passant(m)]


def _exchange(b: chess.Board, sq: int, side: bool, on_square: int) -> int:
    """Value for `side` of starting captures on sq, where the piece there is worth on_square."""
    gains = []
    while True:
        cands = [a for a in b.attackers(side, sq) if _can_capture(b, a, sq)]
        if not cands:
            break
        a = min(cands, key=lambda x: (b.piece_at(x).piece_type == chess.KING, VALUES[b.piece_at(x).piece_type]))
        mover = b.piece_at(a)
        b.remove_piece_at(a)
        if mover.piece_type == chess.PAWN and chess.square_rank(sq) in (0, 7):
            # Capturing onto the last rank promotes: the pawn becomes a queen worth 8 more.
            gains.append(on_square + VALUES[chess.QUEEN] - VALUES[chess.PAWN])
            mover = chess.Piece(chess.QUEEN, mover.color)
        else:
            gains.append(on_square)
        b.set_piece_at(sq, mover)
        if mover.piece_type == chess.KING:
            break
        on_square, side = VALUES[mover.piece_type], not side
    v = 0
    for g in reversed(gains):
        v = max(0, g - v)
    return v


def see(board: chess.Board, sq: int) -> int:
    """Static exchange evaluation: the material the opponent of the piece on sq wins by starting a
    capture sequence there, each side taking with its cheapest piece and free to stop at any point.
    0 means taking does not win material. Pieces behind the first attacker (x-rays) join in as the
    line opens; pinned pieces and a king walking into a defended square do not take part. A pawn
    taking on the last rank promotes to a queen, and a pawn that has just moved two squares can be
    taken en passant (the exchange then continues on the square behind it)."""
    target = board.piece_at(sq)
    if target is None or target.piece_type == chess.KING:
        return 0
    best = _exchange(board.copy(stack=False), sq, not target.color, VALUES[target.piece_type])
    for frm in _ep_capturers(board, sq):
        b = board.copy(stack=False)
        b.push(chess.Move(frm, board.ep_square))
        best = max(best, VALUES[chess.PAWN] - _exchange(b, board.ep_square, target.color, VALUES[chess.PAWN]))
    return best


def _relative_pins(board: chess.Board) -> list[str]:
    """A piece that cannot move without exposing a more valuable piece (not the king) behind it on
    the same line to a bishop, rook or queen. Only pins that cost something are listed: the piece
    behind is worth more than the pinning piece, or has no defender."""
    out = []
    for s, slider in board.piece_map().items():
        if slider.piece_type not in (chess.BISHOP, chess.ROOK, chess.QUEEN):
            continue
        for p in board.attacks(s):
            front = board.piece_at(p)
            if front is None or front.color == slider.color or front.piece_type == chess.KING:
                continue
            df = (chess.square_file(p) > chess.square_file(s)) - (chess.square_file(p) < chess.square_file(s))
            dr = (chess.square_rank(p) > chess.square_rank(s)) - (chess.square_rank(p) < chess.square_rank(s))
            f, r = chess.square_file(p) + df, chess.square_rank(p) + dr
            while 0 <= f < 8 and 0 <= r < 8:
                back = board.piece_at(chess.square(f, r))
                if back is not None:
                    bsq = chess.square(f, r)
                    if (back.color == front.color and back.piece_type != chess.KING
                            and VALUES[back.piece_type] > VALUES[front.piece_type]
                            and (VALUES[back.piece_type] > VALUES[slider.piece_type]
                                 or not board.attackers(back.color, bsq))):
                        who = "White" if front.color else "Black"
                        out.append(f"{who} {NAMES[front.piece_type]} on {chess.square_name(p)} pinned to the "
                                   f"{NAMES[back.piece_type]} on {chess.square_name(bsq)} by the "
                                   f"{NAMES[slider.piece_type]} on {chess.square_name(s)}")
                    break
                f, r = f + df, r + dr
    return sorted(out)


def _mate_in_one(board: chess.Board) -> str | None:
    for mv in board.legal_moves:
        board.push(mv)
        mate = board.is_checkmate()
        board.pop()
        if mate:
            return board.san(mv)
    return None


def _mate_threats(board: chess.Board) -> list[str]:
    """The opponent's mates in one if the side to move passed: the threat a move has to meet.
    Empty when in check (no pass is possible) and in positions where a pass is illegal."""
    if board.is_check():
        return []
    b = board.copy(stack=False)
    b.push(chess.Move.null())
    if b.is_check():                            # the side to move already gives check: not a real position
        return []
    out = []
    for mv in b.legal_moves:
        san = b.san(mv)
        if san.endswith("#"):
            out.append(san)
    return sorted(out)


def _recapture_allows_mate(board: chess.Board) -> list[str]:
    """Captures for the side to move that the exchange count calls even or losing, but that win the
    piece because every way of taking back allows mate in one."""
    out = []
    for m in list(board.legal_moves):
        victim = board.piece_at(m.to_square)
        if victim is None or see(board, m.to_square) > 0:
            continue
        san = board.san(m)
        board.push(m)
        recaptures = [r for r in board.legal_moves if r.to_square == m.to_square]
        lines = []
        for r in recaptures:
            r_san = board.san(r)
            board.push(r)
            mate = _mate_in_one(board)
            board.pop()
            if mate is None:
                break
            lines.append(f"{r_san} {mate}")
        board.pop()
        if recaptures and len(lines) == len(recaptures):
            out.append(f"{san} wins the {NAMES[victim.piece_type]} on {chess.square_name(m.to_square)}: "
                       f"every recapture allows mate ({'; '.join(lines)})")
    return sorted(out)


def _discovered_attacks(board: chess.Board) -> list[str]:
    """Moves for the side to move that open a line for one of its own bishops, rooks or queens onto
    an enemy piece. Listed only when the opened line gives check or the piece it now hits loses
    material to a capture sequence (see()). The moving piece may make its own threat as well."""
    me = board.turn
    sliders = [s for s, p in board.piece_map().items()
               if p.color == me and p.piece_type in (chess.BISHOP, chess.ROOK, chess.QUEEN)]
    before = {s: board.attacks(s) for s in sliders}
    groups: dict[tuple, list[str]] = {}       # (moving piece square, hits) -> moves that make them
    for m in list(board.legal_moves):
        if m.from_square in before:
            continue
        san = board.san(m)
        board.push(m)
        hits = []
        for s in sliders:
            if board.piece_at(s) is None:                 # captured en passant cannot happen to a slider
                continue
            for t in board.attacks(s) & ~before[s]:
                victim = board.piece_at(t)
                if victim is None or victim.color == me or t == m.to_square:
                    continue
                slider = NAMES[board.piece_at(s).piece_type]
                if victim.piece_type == chess.KING:
                    hits.append(f"discovered check from the {slider} on {chess.square_name(s)}")
                elif see(board, t) > 0:
                    hits.append(f"the {slider} on {chess.square_name(s)} now hits the "
                                f"{NAMES[victim.piece_type]} on {chess.square_name(t)}")
        board.pop()
        if hits:
            groups.setdefault((m.from_square, tuple(sorted(hits))), []).append(san)
    return sorted(f"{', '.join(sans)}: {'; '.join(hits)}" for (_, hits), sans in groups.items())


def facts(board: chess.Board) -> dict:
    """What is true on the board right now, computed by the rules alone."""
    side = board.turn
    hanging, attacked_by_lower, pinned, loses = [], [], [], []
    sole = {}                                   # defender square -> attacked pieces it alone defends
    for sq, piece in board.piece_map().items():
        if piece.piece_type == chess.KING:
            continue
        attackers = board.attackers(not piece.color, sq)
        if board.is_pinned(piece.color, sq):
            pinned.append(f"{NAMES[piece.piece_type]} {chess.square_name(sq)}")
        if not attackers:
            ep_gain = see(board, sq)            # only en passant can take it
            if ep_gain > 0:
                who = "White" if piece.color else "Black"
                loses.append(f"{who} pawn on {chess.square_name(sq)}: {'Black' if piece.color else 'White'} "
                             f"wins {ep_gain} by capturing")
            continue
        who = "White" if piece.color else "Black"
        label = f"{who} {NAMES[piece.piece_type]} on {chess.square_name(sq)}"
        gain = see(board, sq)
        defenders = board.attackers(piece.color, sq)
        able = [a for a in attackers if _can_capture(board, a, sq)]
        if not defenders:
            if able:
                hanging.append(label)
        else:
            # A king can never capture a defended piece, so only other pieces can win material here.
            capturers = [VALUES[board.piece_at(a).piece_type] for a in able if board.piece_at(a).piece_type != chess.KING]
            if capturers and min(capturers) < VALUES[piece.piece_type]:
                attacked_by_lower.append(label)
            if len(defenders) == 1:
                sole.setdefault(next(iter(defenders)), []).append(label)
        if gain > 0:
            loses.append(f"{label}: {'Black' if piece.color else 'White'} wins {gain} by capturing")
    overloaded = []
    for d, pieces in sorted(sole.items()):
        if len(pieces) >= 2:
            dp = board.piece_at(d)
            overloaded.append(f"{'White' if dp.color else 'Black'} {NAMES[dp.piece_type]} on {chess.square_name(d)} "
                              f"is the only defender of: " + "; ".join(sorted(pieces)))
    material = sum(VALUES[p.piece_type] * (1 if p.color else -1) for p in board.piece_map().values())
    mate_in_one = []
    for mv in board.legal_moves:
        board.push(mv)
        if board.is_checkmate():
            board.pop(); mate_in_one.append(board.san(mv)); continue
        board.pop()
    return {
        "side_to_move": "White" if side else "Black",
        "in_check": board.is_check(),
        "material_white_minus_black": material,
        "hanging_pieces": sorted(hanging),
        "attacked_by_a_cheaper_piece": sorted(attacked_by_lower),
        "loses_material_to_capture": sorted(loses),
        "pinned_pieces": pinned,
        "pinned_to_a_more_valuable_piece": _relative_pins(board),
        "overloaded_defenders": overloaded,
        "captures_where_recapturing_allows_mate": _recapture_allows_mate(board),
        "discovered_attacks": _discovered_attacks(board),
        "mate_in_one_for_side_to_move": mate_in_one,
        "mate_threatened_by_opponent": _mate_threats(board),
        "checks_available": sorted(board.san(m) for m in board.legal_moves if board.gives_check(m)),
        "legal_moves": board.legal_moves.count(),
    }


class Analyst:
    def __init__(self, path: str | None = None, threads: int = 8, hash_mb: int = 256):
        self.engine = chess.engine.SimpleEngine.popen_uci(path or engine_path())
        self.engine.configure({"Threads": threads, "Hash": hash_mb})
        self.name = self.engine.id.get("name", "engine")

    def close(self) -> None:
        # at interpreter exit the engine's event loop may already be gone: quit politely if we
        # can, otherwise kill the process, and never raise or block shutdown
        try:
            self.engine.quit()
        except Exception:
            try:
                self.engine.close()
            except Exception:
                pass

    def position(self, fen: str, seconds: float = 1.0, lines: int = 3) -> dict:
        board = chess.Board(fen)
        infos = self.engine.analyse(board, chess.engine.Limit(time=seconds), multipv=lines)
        out = []
        for info in infos:
            pv = info.get("pv", [])[:8]
            out.append({"eval": describe_score(info["score"]), "line": board.variation_san(pv) if pv else ""})
        return {"fen": fen, "engine": self.name, "top_lines": out, "facts": facts(board)}

    def review(self, pgn: str, seconds_per_move: float = 0.15, key_moments: int = 5) -> dict:
        game = chess.pgn.read_game(io.StringIO(pgn))
        if game is None:
            raise ValueError("not a PGN game")
        board = game.board()
        limit = chess.engine.Limit(time=seconds_per_move)
        info = self.engine.analyse(board, limit)
        moves, loss = [], {chess.WHITE: [], chess.BLACK: []}
        for node in game.mainline():
            mv, mover = node.move, board.turn
            before = info
            best = before.get("pv", [None])[0]
            fen_before, san = board.fen(), board.san(mv)
            best_san = board.san(best) if best else None
            best_line = board.variation_san(before["pv"][:6]) if before.get("pv") else ""
            board.push(mv)
            info = self.engine.analyse(board, limit) if not board.is_game_over() else None
            cp_before = cp_white(before["score"])
            if info is not None:
                cp_after = cp_white(info["score"])
            else:
                cp_after = MATE_CP if board.is_checkmate() and not board.turn else (-MATE_CP if board.is_checkmate() else 0)
            sign = 1 if mover == chess.WHITE else -1
            drop = max(0.0, win_chances(sign * cp_before) - win_chances(sign * cp_after))
            loss[mover].append(max(0, sign * (acpl_cap(cp_before) - acpl_cap(cp_after))))
            moves.append({
                "ply": len(moves) + 1, "move_number": (len(moves) // 2) + 1, "side": "White" if mover else "Black",
                "played": san, "best": best_san, "best_line": best_line,
                "eval_before": describe_score(before["score"]),
                "eval_after": describe_score(info["score"]) if info else ("checkmate" if board.is_checkmate() else "game over"),
                "win_chance_drop": round(drop, 3), "grade": grade(drop) if san != best_san else None,
                "fen_before": fen_before,
            })
        h = game.headers
        worst = sorted((m for m in moves if m["grade"]), key=lambda m: -m["win_chance_drop"])[:key_moments]
        for m in worst:
            m["facts_before"] = facts(chess.Board(m["fen_before"]))
        count = lambda side, g: sum(1 for m in moves if m["side"] == side and m["grade"] == g)
        summary = {}
        for side, col in (("White", chess.WHITE), ("Black", chess.BLACK)):
            summary[side] = {"player": h.get(side, "?"), "elo": h.get(f"{side}Elo", ""),
                             "average_centipawn_loss": round(sum(loss[col]) / max(1, len(loss[col]))),
                             "inaccuracies": count(side, "inaccuracy"), "mistakes": count(side, "mistake"), "blunders": count(side, "blunder")}
        return {"engine": self.name, "seconds_per_move": seconds_per_move, "result": h.get("Result", "*"),
                "opening": h.get("Opening", ""), "summary": summary,
                "key_moments": sorted(worst, key=lambda m: m["ply"]), "moves": moves}
