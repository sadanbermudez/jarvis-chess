"""Facts, grading and claim checks on positions with an unambiguous answer."""
import json

import chess
import pytest

from jarvis_chess import analysis, claims, server, sources
from jarvis_chess.analysis import Analyst, facts, grade, win_chances

HANGING = "4k3/8/8/4n3/8/8/4Q3/4K3 w - - 0 1"        # Qe2 attacks an undefended Ne5
CHEAPER = "4k3/8/3p4/4n3/3P4/8/8/4K3 w - - 0 1"      # Ne5 defended by d6, attacked by pawn d4
PIN = "4k3/4n3/8/8/8/8/8/4R1K1 w - - 0 1"            # Ne7 pinned to Ke8 by Re1
BACK_RANK = "6k1/5ppp/8/8/8/8/8/R5K1 w - - 0 1"      # Ra8#
KING_ONLY = "8/8/8/8/8/3qk3/3r4/3K4 w - - 0 1"      # Rd2 defended by Qd3, attacked only by Kd1
SCHOLAR = """[Event "test"]
[White "A"]
[Black "B"]
[Result "1-0"]

1. e4 e5 2. Bc4 Nc6 3. Qh5 Nf6 4. Qxf7# 1-0
"""

@pytest.fixture(autouse=True, scope="module")
def _stop_server_engine():
    yield
    server.shutdown()


def _have_engine():
    try:
        analysis.engine_path()
        return True
    except FileNotFoundError:
        return False


engine_missing = pytest.mark.skipif(not _have_engine(), reason="Stockfish not installed")


def test_hanging_piece():
    f = facts(chess.Board(HANGING))
    assert f["hanging_pieces"] == ["Black knight on e5"]
    assert f["attacked_by_a_cheaper_piece"] == []


def test_defended_piece_attacked_by_cheaper_is_not_hanging():
    f = facts(chess.Board(CHEAPER))
    assert f["hanging_pieces"] == []
    assert f["attacked_by_a_cheaper_piece"] == ["Black knight on e5"]


def test_king_is_not_a_cheaper_attacker():
    # A king cannot capture a defended piece, so it must not count as "attacked by a cheaper piece".
    f = facts(chess.Board(KING_ONLY))
    assert f["attacked_by_a_cheaper_piece"] == []
    assert f["hanging_pieces"] == []


def test_pin_and_mate_in_one():
    assert "knight e7" in facts(chess.Board(PIN))["pinned_pieces"]
    assert facts(chess.Board(BACK_RANK))["mate_in_one_for_side_to_move"] == ["Ra8#"]


def test_grading_follows_lichess_thresholds():
    assert win_chances(0) == 0
    assert grade(0.05) is None and grade(0.1) == "inaccuracy" and grade(0.2) == "mistake" and grade(0.35) == "blunder"


def test_claims_without_engine():
    r = claims.check(chess.Board(HANGING), [
        {"type": "hanging", "square": "e5"},
        {"type": "hanging", "square": "e2"},
        {"type": "material", "side": "white"},
        {"type": "in_check"},
        {"type": "best_move", "move": "Qxe5"},
        {"type": "teleport"},
    ])
    assert [x["verdict"] for x in r] == [True, False, True, False, None, None]
    assert claims.score(r) == {"checkable": 4, "true": 2, "false": 2, "faithfulness": 0.5}


def test_pgn_summary():
    s = sources.summarize(SCHOLAR, "test")
    assert (s["white"], s["black"], s["result"], s["plies"]) == ("A", "B", "1-0", 7)


@engine_missing
def test_engine_review_finds_the_blunder():
    a = Analyst(threads=2, hash_mb=32)
    try:
        r = a.review(SCHOLAR, seconds_per_move=0.1)
        nf6 = [m for m in r["moves"] if m["played"] == "Nf6"][0]
        assert nf6["grade"] == "blunder" and nf6["best"] in ("g6", "Qe7", "Qf6")
        assert r["summary"]["Black"]["blunders"] >= 1
        assert r["moves"][-1]["eval_after"] == "checkmate"
        best = claims.check(chess.Board(BACK_RANK), [{"type": "best_move", "move": "Ra8#"}, {"type": "advantage", "side": "black"}], a.engine)
        assert [x["verdict"] for x in best] == [True, False]
    finally:
        a.close()


@engine_missing
def test_server_tools_with_pgn():
    out = json.loads(server.review_game(SCHOLAR, seconds_per_move=0.05, key_moments=3))
    assert out["result"] == "1-0" and out["key_moments"]
    assert "facts_before" in out["key_moments"][0]
    pos = json.loads(server.analyse_position(BACK_RANK, seconds=0.2, lines=2))
    assert pos["top_lines"][0]["line"] == "1. Ra8#"


XRAY = "4r1k1/8/8/4n3/8/8/4R3/4R1K1 w - - 0 1"      # Ne5 defended once by Re8, attacked by doubled rooks
PINNED_ATTACKER = "3k4/8/3b4/4N3/8/8/8/3R2K1 w - - 0 1"  # Bd6 is pinned to Kd8, so it cannot take Ne5
REL_PIN = "4q1k1/8/2n5/1B6/8/8/8/6K1 w - - 0 1"     # Nc6 pinned to Qe8 by Bb5
OVERLOAD = "7k/3q4/2n1n3/1B6/8/8/8/4R1K1 w - - 0 1"  # Qd7 alone defends Nc6 and Ne6, both attacked


def test_exchange_counts_xray_attackers():
    f = facts(chess.Board(XRAY))
    assert f["hanging_pieces"] == [] and f["attacked_by_a_cheaper_piece"] == []
    assert f["loses_material_to_capture"] == ["Black knight on e5: White wins 3 by capturing"]
    assert analysis.see(chess.Board(XRAY), chess.E5) == 3


def test_exchange_on_defended_piece_attacked_by_cheaper():
    # Ne5 defended by d6, taken by d4: White wins knight for pawn, net 2
    assert analysis.see(chess.Board(CHEAPER), chess.E5) == 2


def test_pinned_attacker_does_not_make_a_piece_hang():
    f = facts(chess.Board(PINNED_ATTACKER))
    assert f["hanging_pieces"] == ["Black bishop on d6"]          # Rd1 takes it; the knight is safe
    assert f["loses_material_to_capture"] == ["Black bishop on d6: White wins 3 by capturing"]
    assert "bishop d6" in f["pinned_pieces"]


def test_king_cannot_win_a_defended_piece():
    assert analysis.see(chess.Board(KING_ONLY), chess.D2) == 0


def test_relative_pin_and_overloaded_defender():
    assert facts(chess.Board(REL_PIN))["pinned_to_a_more_valuable_piece"] == [
        "Black knight on c6 pinned to the queen on e8 by the bishop on b5"]
    f = facts(chess.Board(OVERLOAD))
    assert f["overloaded_defenders"] == [
        "Black queen on d7 is the only defender of: Black knight on c6; Black knight on e6"]


def test_new_claim_types():
    r = claims.check(chess.Board(XRAY), [{"type": "loses_material", "square": "e5"},
                                         {"type": "loses_material", "square": "e2"}])
    assert [x["verdict"] for x in r] == [True, False]
    r = claims.check(chess.Board(OVERLOAD), [{"type": "overloaded", "square": "d7"},
                                             {"type": "overloaded", "square": "c6"}])
    assert [x["verdict"] for x in r] == [True, False]


def test_cheap_pin_to_a_defended_piece_is_not_listed():
    # Qe2 "pins" the e5 pawn to the knight on e6, but the knight is defended and worth less than the queen
    assert facts(chess.Board("4k3/3p4/4n3/4p3/8/8/4Q3/4K3 w - - 0 1"))["pinned_to_a_more_valuable_piece"] == []


def test_capture_that_promotes_counts_the_new_queen():
    # bxa8=Q takes a rook and makes a queen: 5 + 8
    assert analysis.see(chess.Board("r3k3/1P6/8/8/8/8/8/4K3 w - - 0 1"), chess.A8) == 13
    # Nb6 recaptures the new queen: White still wins rook for pawn
    assert analysis.see(chess.Board("r3k3/1P6/1n6/8/8/8/8/4K3 w - - 0 1"), chess.A8) == 4


def test_en_passant_capture():
    f = facts(chess.Board("4k3/8/8/3pP3/8/8/8/4K3 w - d6 0 1"))
    assert f["loses_material_to_capture"] == ["Black pawn on d5: White wins 1 by capturing"]
    # c7 retakes on d6, so en passant only trades pawns
    assert analysis.see(chess.Board("4k3/2p5/8/3pP3/8/8/8/4K3 w - d6 0 1"), chess.D5) == 0
    # without the en passant right the pawn is safe
    assert analysis.see(chess.Board("4k3/8/8/3pP3/8/8/8/4K3 w - - 0 1"), chess.D5) == 0


BACK_RANK_DEFENDER = "2r3k1/5ppp/8/2b5/8/8/5P2/2Q1R1K1 w - - 0 1"   # Qxc5 Rxc5 Re8#


def test_capture_wins_when_recapture_allows_mate():
    f = facts(chess.Board(BACK_RANK_DEFENDER))
    assert analysis.see(chess.Board(BACK_RANK_DEFENDER), chess.C5) == 0   # the count alone says even
    assert f["captures_where_recapturing_allows_mate"] == [
        "Qxc5 wins the bishop on c5: every recapture allows mate (Rxc5 Re8#)"]
    r = claims.check(chess.Board(BACK_RANK_DEFENDER), [{"type": "loses_material", "square": "c5"}])
    assert r[0]["verdict"] is True
    # without the rook on e1 there is no mate behind the recapture
    assert facts(chess.Board("2r3k1/5ppp/8/2b5/8/8/5P2/2Q3K1 w - - 0 1"))["captures_where_recapturing_allows_mate"] == []


def test_discovered_attack_and_check():
    f = facts(chess.Board("4k2r/8/8/8/8/8/1N6/B5K1 w - - 0 1"))      # knight b2 screens Ba1 from Rh8
    assert f["discovered_attacks"] == ["Nc4, Na4, Nd3, Nd1: the bishop on a1 now hits the rook on h8"]
    f = facts(chess.Board("4k3/8/8/4N3/8/8/8/4R1K1 w - - 0 1"))
    assert len(f["discovered_attacks"]) == 1 and "discovered check from the rook on e1" in f["discovered_attacks"][0]
    # a second knight on c3 still blocks the diagonal
    assert facts(chess.Board("4k2r/8/8/8/8/2N5/1N6/B5K1 w - - 0 1"))["discovered_attacks"] == []
    r = claims.check(chess.Board("4k2r/8/8/8/8/8/1N6/B5K1 w - - 0 1"),
                     [{"type": "discovered_attack", "move": "Nd3"}, {"type": "discovered_attack", "move": "Kf2"}])
    assert [x["verdict"] for x in r] == [True, False]


def test_mate_threat_if_side_to_move_passes():
    back_rank = "4r1k1/5ppp/8/8/Q7/8/5PPP/6K1 w - - 0 1"         # White to move, Black threatens Re1#
    assert facts(chess.Board(back_rank))["mate_threatened_by_opponent"] == ["Re1#"]
    assert facts(chess.Board("4r1k1/5ppp/8/8/Q7/8/5PPP/3R2K1 w - - 0 1"))["mate_threatened_by_opponent"] == []
    assert facts(chess.Board("4k3/8/8/8/8/8/4r3/4K3 w - - 0 1"))["mate_threatened_by_opponent"] == []  # in check
    r = claims.check(chess.Board(back_rank), [{"type": "mate_threat", "move": "Re1#"}, {"type": "mate_threat"},
                                              {"type": "mate_threat", "move": "Re2#"}])
    assert [x["verdict"] for x in r] == [True, True, False]
