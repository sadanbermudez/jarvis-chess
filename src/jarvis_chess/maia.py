"""What a human at a given rating would likely play: the Maia neural networks (Maia-1, McIlroy-Young
et al. 2020, trained on Lichess games in rating bands 1100 to 1900) run through lc0 at one node, so
the answer is the network's move probabilities, not a search.

Optional. Set MAIA_LC0 to lc0.exe and MAIA_NETS to the folder holding maia-1100.pb.gz ...
maia-1900.pb.gz; when either is missing, available() is False and callers leave the field out.
"""
from __future__ import annotations

import os
import re
import subprocess
import threading
from pathlib import Path

import chess

RATINGS = tuple(range(1100, 2000, 100))
_DEFAULT_LC0 = r"D:\pocket-coach\engines\lc0\lc0.exe"
_DEFAULT_NETS = r"D:\pocket-coach\engines\maia"
_STAT = re.compile(r"info string (\S+)\s.*\(P:\s*([\d.]+)%\)")


def _paths() -> tuple[Path, Path]:
    return Path(os.environ.get("MAIA_LC0", _DEFAULT_LC0)), Path(os.environ.get("MAIA_NETS", _DEFAULT_NETS))


def available() -> bool:
    lc0, nets = _paths()
    return lc0.is_file() and (nets / "maia-1500.pb.gz").is_file()


def band(rating: int) -> int:
    """The Maia network nearest to the rating (Maia-1 covers 1100 to 1900)."""
    return min(RATINGS, key=lambda r: abs(r - rating))


def human_moves(fen: str, rating: int = 1500, top: int = 3, timeout: float = 30.0) -> dict | None:
    """{"rating_band": 1500, "model": "Maia-1", "moves": [{"move": "Bc4", "probability": 0.22}, ...]},
    or None when Maia is not installed. Probabilities are the network's policy for this position."""
    if not available():
        return None
    board = chess.Board(fen)
    if board.is_game_over():
        return {"rating_band": band(rating), "model": "Maia-1", "moves": []}
    lc0, nets = _paths()
    r = band(rating)
    proc = subprocess.Popen([str(lc0), f"--weights={nets / f'maia-{r}.pb.gz'}", "--threads=1",
                             "--verbose-move-stats"], stdin=subprocess.PIPE, stdout=subprocess.PIPE,
                            stderr=subprocess.DEVNULL, text=True, bufsize=1,
                            creationflags=getattr(subprocess, "CREATE_NO_WINDOW", 0))
    stats = {}
    timer = threading.Timer(timeout, proc.kill)    # a stuck lc0 ends the read loop instead of hanging
    timer.start()
    try:
        proc.stdin.write(f"uci\nisready\nposition fen {fen}\ngo nodes 1\n")
        proc.stdin.flush()
        for line in proc.stdout:                 # quit only after bestmove, or lc0 stops before searching
            m = _STAT.match(line)
            if m and m.group(1) != "node":
                stats[m.group(1)] = float(m.group(2)) / 100
            if line.startswith("bestmove"):
                break
        else:
            return None                          # killed by the timer or lc0 exited
        proc.stdin.write("quit\n")
        proc.stdin.flush()
        proc.wait(timeout=10)
    except (OSError, subprocess.TimeoutExpired):
        proc.kill()
        return None
    finally:
        timer.cancel()
    moves = []
    for uci, p in sorted(stats.items(), key=lambda x: -x[1]):
        try:
            mv = chess.Move.from_uci(uci)
        except ValueError:
            continue
        if mv in board.legal_moves:
            moves.append({"move": board.san(mv), "probability": round(p, 3)})
        if len(moves) == top:
            break
    return {"rating_band": r, "model": "Maia-1", "moves": moves}
