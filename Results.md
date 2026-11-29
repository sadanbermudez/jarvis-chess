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

## 2026-11-29 12:07: On a new branch backlog/claim-types (not main): the eval prompt asks for 8 claim types but the checker handles 12 (loses_material, overloaded, discovered_attack, mate_threat missing from the prompt). Add the missing ones to the prompt with one example each, add a test that prompt and CLAIM_TYPES list the same types, run pytest. Do not run the eval; note that old scores are not comparable after this.
Account A · 3 min · done · $0.43 est.

STATUS: done

- **What changed:** on branch `backlog/claim-types`, the eval prompt in `evals/faithfulness.py` now asks for all 12 claim types, each with one example. That means `loses_material`, `overloaded`, `discovered_attack` and `mate_threat` are added to both the prompt and `CLAIM_TYPES`. I also fixed the docstring that still said "eight types".
- **New tests:** two tests in `tests/test_faithfulness_parse.py`. One checks that the prompt lists exactly the types in `CLAIM_TYPES`, with none listed twice. The other checks that `CLAIM_TYPES` matches the types the checker (`claims.py`) documents and handles.
- **Other edits:** version bumped to 0.8.1, and the out-of-date README "Next steps" note now says old scores are not comparable. Committed as c4bb95d, which includes only my four files. `Backlog.md` was not touched.
- **Check:** the project has no `check.sh` and no `CLAUDE.md`, so I ran `pytest`: 58 passed. There is no build step.
- **Not verified:** I did not run the eval, so nobody has yet seen how the model handles the four new types.
- **Comparability:** scores from earlier runs used the 8-type prompt and are not comparable with runs from now on.
- **Left:** re-run the eval on the same frozen set to get a new baseline. `docs/DECISIONS.md` and `evals/faithfulness-report.md` still say "eight types"; I left them as is because they describe past runs.
