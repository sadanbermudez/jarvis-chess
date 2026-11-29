# Backlog results

Written by the Director's backlog runner, newest last.

## 2026-11-29 12:00: README "Next steps" look stale (grounded_current already exists in evals/faithfulness.py and claim names match the code). Bring README next steps in line with the code and evals/results; docs only, no code changes; run the test suite to confirm nothing else changed.
Account A · 2 min · done · $0.60 est.

STATUS: done
- I rewrote the README "Next" section to match the code. `grounded_current` is built but has never been scored: `evals/results/` only has the first run (grounded and ungrounded). The section now points to `scripts/eval_with_local_llm.sh` for the three-condition run. It also notes that the eval prompt only asks for 8 claim types, while the checker also handles `loses_material`, `overloaded`, `discovered_attack` and `mate_threat`. The by-hand labelling steps are kept.
- I also fixed two other stale lines in the README: the test count (it said 9 + 5, the real number was 55) and the `check_claims` list, which was missing "mate threat".
- Committed as 6de5a5f, README.md only. This project has no CLAUDE.md or `check.sh`, so I ran `pytest`: 55 passed before the edit and 56 passed after.
- The extra test comes from another session, which is editing `analysis.py`, `claims.py` and `tests/test_chess.py` right now. I didn't touch those files, so the "55 tests" in the README may already be out of date.
- Not verified: I didn't render the README to look at it. The version wasn't bumped because these were doc changes only.
- Left: once the queued eval run finishes, its numbers need to go into the README's "Measured" section.
