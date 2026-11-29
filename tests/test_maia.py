"""Maia (human move prediction) is optional: tests run against it only where it is installed."""
import json

import pytest

from jarvis_chess import analysis, maia, server

needs_maia = pytest.mark.skipif(not maia.available(), reason="Maia/lc0 not installed")


def test_band_picks_nearest_network():
    assert maia.band(800) == 1100 and maia.band(1549) == 1500 and maia.band(2600) == 1900


def test_missing_install_returns_none(monkeypatch, tmp_path):
    monkeypatch.setenv("MAIA_LC0", str(tmp_path / "nope.exe"))
    assert not maia.available()
    assert maia.human_moves("4k3/8/8/8/8/8/8/4K3 w - - 0 1") is None


@needs_maia
def test_human_moves_back_rank_mate():
    r = maia.human_moves("6k1/5ppp/8/8/8/8/5PPP/3R2K1 w - - 0 1", 1100, 3)
    assert r["rating_band"] == 1100 and r["moves"][0]["move"] == "Rd8#"
    assert 0 < r["moves"][0]["probability"] <= 1


@needs_maia
def test_game_over_has_no_moves():
    assert maia.human_moves("4k3/4Q3/4K3/8/8/8/8/8 b - - 0 1")["moves"] == []


@needs_maia
def test_analyse_position_with_rating():
    try:
        analysis.engine_path()
    except FileNotFoundError:
        pytest.skip("Stockfish not installed")
    r = json.loads(server.analyse_position("6k1/5ppp/8/8/8/8/5PPP/3R2K1 w - - 0 1", seconds=0.2, lines=1, rating=1500))
    assert r["human_moves"]["moves"][0]["move"] == "Rd8#"
    server.shutdown()
