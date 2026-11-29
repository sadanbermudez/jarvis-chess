"""The replay page builds from the frozen set and eval results, and embeds valid data."""
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))
import replay_page  # noqa: E402


def test_replay_page_embeds_games_and_verdicts(tmp_path):
    out = tmp_path / "replay.html"
    assert replay_page.main(["--out", str(out)]) == 0
    page = out.read_text(encoding="utf-8")
    data = json.loads(re.search(r"const DATA = (.*?);\n", page, re.S).group(1).replace("<\/", "</"))
    g = data["games"][0]
    assert len(g["fens"]) == len(g["sans"]) + 1 == len(g["evals"])
    assert g["moments"], "key moments carried over"
    m = next(iter(g["moments"].values()))
    assert "legal_moves" in m["facts"]
    verdicts = {c["verdict"] for x in g["moments"].values() for cm in x["commentary"].values() for c in cm["claims"]}
    assert verdicts & {True, False}
    assert "<script src" not in page          # self-contained: nothing loaded from the network


def test_replay_page_without_results(tmp_path):
    out = tmp_path / "board.html"
    assert replay_page.main(["--no-results", "--out", str(out)]) == 0
    assert '"commentary": {}' in out.read_text(encoding="utf-8")
