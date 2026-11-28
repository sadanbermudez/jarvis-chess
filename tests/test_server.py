"""Server tools that read the patterns report: my_patterns and drills."""
import json

import pytest

from jarvis_chess import server

FEN = "r1bqkbnr/pppp1ppp/2n5/4p3/4P3/5N2/PPPP1PPP/RNBQKB1R w KQkq - 2 3"


def drill(drop, tags, phase="opening", opening="Italian Game"):
    return {"fen": FEN, "best": "Bb5", "best_line": "Bb5 a6", "played": "Nc3", "drop": drop, "tags": tags,
            "phase": phase, "opening": opening, "url": "https://lichess.org/x#5", "created": 0}


@pytest.fixture
def report(tmp_path, monkeypatch):
    r = {"user": "me", "chesscom": None, "made": "2026-11-28T10:00:00", "nodes_per_position": 1000,
         "summary": {"games": 2, "errors": 3, "per_40_moves": 2.5},
         "drills": [drill(0.5, ["hung_piece"]), drill(0.4, ["missed_tactic"], "middlegame", "Sicilian Defense"),
                    drill(0.3, ["hung_piece", "threw_win"], "endgame")]}
    path = tmp_path / "patterns.json"
    path.write_text(json.dumps(r), encoding="utf-8")
    monkeypatch.setattr(server, "PATTERNS", path)
    return r


def test_missing_report_says_how_to_make_one(tmp_path, monkeypatch):
    monkeypatch.setattr(server, "PATTERNS", tmp_path / "none.json")
    with pytest.raises(ValueError, match="python -m jarvis_chess.patterns"):
        server.my_patterns()


def test_my_patterns_returns_summary_and_age(report):
    out = json.loads(server.my_patterns())
    assert out["summary"]["games"] == 2
    assert out["drills_available"] == 3
    assert out["age_days"] >= 0
    assert "drills" not in out


def test_drills_filters_and_adds_facts(report):
    out = json.loads(server.drills(count=5, tag="hung_piece"))
    assert [d["drop"] for d in out] == [0.5, 0.3]
    assert out[0]["to_move"] == "white"
    assert "material_white_minus_black" in out[0]["facts"] and "White" in out[0]["strategy"]
    assert [d["phase"] for d in json.loads(server.drills(phase="middlegame"))] == ["middlegame"]
    assert len(json.loads(server.drills(opening="sicilian"))) == 1
    assert len(json.loads(server.drills(count=1))) == 1
