# Backlog

Tasks for the Director to run unattended on spare account capacity (one line each, plain words).
`[ ]` waiting, `[~]` running, `[x]` done, `[!]` needs you. Reports go to Results.md.

- [x] README "Next steps" look stale (grounded_current already exists in evals/faithfulness.py and claim names match the code). Bring README next steps in line with the code and evals/results; docs only, no code changes; run the test suite to confirm nothing else changed.  (done 2026-11-29, Results.md)
- [x] On a new branch backlog/claim-types (not main): the eval prompt asks for 8 claim types but the checker handles 12 (loses_material, overloaded, discovered_attack, mate_threat missing from the prompt). Add the missing ones to the prompt with one example each, add a test that prompt and CLAIM_TYPES list the same types, run pytest. Do not run the eval; note that old scores are not comparable after this.  (done 2026-11-29, Results.md)
