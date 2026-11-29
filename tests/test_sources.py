"""Network fetching without the network: retries, give-ups and the error messages, with urlopen faked."""
import io
import json
import urllib.error

import chess
import pytest

from jarvis_chess import sources
from jarvis_chess.analysis import acpl_cap
from jarvis_chess.patterns import line_loss


class Resp(io.BytesIO):
    def __enter__(self):
        return self

    def __exit__(self, *a):
        return False


def fake(monkeypatch, outcomes):
    """urlopen that returns or raises each outcome in turn; records the sleeps."""
    calls, sleeps = [], []
    def urlopen(req, timeout=0):
        calls.append(req)
        o = outcomes[len(calls) - 1]
        if isinstance(o, Exception):
            raise o
        return Resp(o)
    monkeypatch.setattr(sources.urllib.request, "urlopen", urlopen)
    return calls, sleeps


def http_error(code, retry_after=None):
    headers = {"Retry-After": retry_after} if retry_after else {}
    return urllib.error.HTTPError("https://x", code, "err", headers, None)


def test_retries_rate_limit_and_server_errors(monkeypatch):
    calls, sleeps = fake(monkeypatch, [http_error(429, "5"), http_error(503), b"ok"])
    assert sources.get("https://x", sleep=sleeps.append) == b"ok"
    assert len(calls) == 3 and sleeps == [5, 4]               # Retry-After honoured, then 2 ** attempt


def test_dropped_connection_is_retried_then_raised(monkeypatch):
    calls, sleeps = fake(monkeypatch, [urllib.error.URLError("reset")] * 4)
    with pytest.raises(urllib.error.URLError):
        sources.get("https://x", sleep=sleeps.append)
    assert len(calls) == 4 and sleeps == [2, 4, 8]


def test_unknown_user_fails_at_once_with_a_clear_message(monkeypatch):
    calls, sleeps = fake(monkeypatch, [http_error(404)])
    with pytest.raises(ValueError, match="check the username"):
        sources.get("https://x", sleep=sleeps.append)
    assert len(calls) == 1 and sleeps == []


def test_user_agent_has_no_contact_unless_set(monkeypatch):
    calls, _ = fake(monkeypatch, [b"ok"])
    sources.get("https://x")
    assert calls[0].get_header("User-agent").startswith("jarvis-chess/") and "@" not in sources.UA


def test_chesscom_walks_archives_newest_first(monkeypatch):
    pgn = '[White "A"]\n[Black "B"]\n[Result "1-0"]\n\n1. e4 e5 1-0\n'
    month = lambda n: json.dumps({"games": [{"pgn": pgn, "url": f"g{n}{i}", "rules": "chess"} for i in range(2)]}).encode()
    fake(monkeypatch, [json.dumps({"archives": ["https://a/m1", "https://a/m2"]}).encode(), month(2), month(1)])
    games = sources.chesscom_recent("someone", count=3)
    assert [g["url"] for g in games] == ["g21", "g20", "g11"]


def test_line_loss_counts_the_recapture():
    # White Bxf7+ Kxf7: White gives a bishop for a pawn; seen from Black, Black loses nothing (gains 2)
    b = chess.Board("rnbqk1nr/pppp1ppp/8/2b1p3/2B1P3/5N2/PPPP1PPP/RNBQK2R w KQkq - 4 4")
    pv = [chess.Move.from_uci("c4f7"), chess.Move.from_uci("e8f7")]
    assert line_loss(b, pv, chess.BLACK) == -2
    assert line_loss(b, pv, chess.WHITE) == 2
    assert line_loss(b, pv[:1], chess.BLACK) == 0             # odd lengths are cut; nothing before the recapture


def test_acpl_counts_a_mate_as_at_most_1000():
    assert acpl_cap(10000) - acpl_cap(-10000) == 2000
    assert acpl_cap(250) == 250
