"""Recent games from the public Lichess and Chess.com APIs (no account or token needed)."""
from __future__ import annotations

import io
import json
import os
import time
import urllib.error
import urllib.request

import chess.pgn

# Generic client name; a contact is added only if the user sets CHESS_CONTACT themselves.
_CONTACT = os.environ.get("CHESS_CONTACT", "").strip()
UA = "jarvis-chess/0.4 (personal game review" + (f"; {_CONTACT}" if _CONTACT else "") + ")"
RETRY_STATUS = {429, 500, 502, 503, 504}


def get(url: str, headers: dict | None = None, timeout: int = 30, tries: int = 4, sleep=time.sleep) -> bytes:
    """GET with retries on rate limits (429), server errors and dropped connections. Waits 2, 4, 8 s,
    or what the server's Retry-After asks (a minute after a 429 by default), at most 60 s. A 404 or
    other client error fails at once: the username or URL is wrong, and waiting will not help."""
    req = urllib.request.Request(url, headers={"User-Agent": UA, **(headers or {})})
    for attempt in range(1, tries + 1):
        try:
            with urllib.request.urlopen(req, timeout=timeout) as r:
                return r.read()
        except urllib.error.HTTPError as e:
            if e.code not in RETRY_STATUS or attempt == tries:
                if e.code == 404:
                    raise ValueError(f"not found: {url} (check the username)") from e
                raise
            wait = 60 if e.code == 429 else 2 ** attempt
            ra = e.headers.get("Retry-After") if e.headers else None
            if ra and ra.isdigit():
                wait = int(ra)
        except (urllib.error.URLError, TimeoutError, ConnectionError):
            if attempt == tries:
                raise
            wait = 2 ** attempt
        sleep(min(wait, 60))
    raise AssertionError("unreachable")


def _get(url: str, accept: str = "application/json", timeout: int = 30) -> bytes:
    return get(url, {"Accept": accept}, timeout)


def summarize(pgn: str, site: str, url: str = "") -> dict:
    game = chess.pgn.read_game(io.StringIO(pgn))
    if game is None:
        raise ValueError("not a PGN game")
    h = game.headers
    return {
        "site": site,
        "url": url or h.get("Link") or h.get("Site", ""),
        "date": h.get("UTCDate") or h.get("Date", ""),
        "white": h.get("White", "?"), "white_elo": h.get("WhiteElo", ""),
        "black": h.get("Black", "?"), "black_elo": h.get("BlackElo", ""),
        "result": h.get("Result", "*"),
        "time_control": h.get("TimeControl", ""),
        "opening": h.get("Opening") or h.get("ECOUrl", "").rsplit("/", 1)[-1].replace("-", " "),
        "plies": sum(1 for _ in game.mainline_moves()),
        "pgn": pgn,
    }


def lichess_recent(username: str, count: int = 5) -> list[dict]:
    raw = _get(f"https://lichess.org/api/games/user/{username}?max={count}&pgnInJson=true&opening=true&clocks=false&evals=false",
               accept="application/x-ndjson")
    games = []
    for line in raw.decode("utf-8").splitlines():
        if line.strip():
            g = json.loads(line)
            games.append(summarize(g["pgn"], "lichess", f"https://lichess.org/{g['id']}"))
    return games


def chesscom_recent(username: str, count: int = 5) -> list[dict]:
    archives = json.loads(_get(f"https://api.chess.com/pub/player/{username}/games/archives"))["archives"]
    games: list[dict] = []
    for month in reversed(archives):                 # newest month first, walk back until we have enough
        monthly = json.loads(_get(month))["games"]
        for g in reversed(monthly):
            if g.get("pgn") and g.get("rules", "chess") == "chess":
                games.append(summarize(g["pgn"], "chess.com", g.get("url", "")))
                if len(games) >= count:
                    return games
    return games


def recent(site: str, username: str, count: int = 5) -> list[dict]:
    site = site.lower().replace(".", "").replace(" ", "")
    if site == "lichess":
        return lichess_recent(username, count)
    if site in ("chesscom", "chess"):
        return chesscom_recent(username, count)
    raise ValueError("site must be 'lichess' or 'chesscom'")
