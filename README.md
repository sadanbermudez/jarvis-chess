# jarvis-chess

[![tests](https://github.com/sadanbermudez/jarvis-chess/actions/workflows/ci.yml/badge.svg)](https://github.com/sadanbermudez/jarvis-chess/actions/workflows/ci.yml)

An MCP server that lets an AI assistant review chess games without making things up. Stockfish and the rules of chess produce every fact; the language model only narrates them, and anything it wants to claim can be checked first.

Built for Jarvis, my local assistant, and for a specific reader: me, a FIDE Master who notices immediately when an "AI coach" invents a tactic.

## Why

Many projects pair an LLM with Stockfish to explain games. They share one weakness: nobody measures how often the explanation is true. In a separate project ([photonics-lab-mcp](https://github.com/sadanbermudez/photonics-lab-mcp)) a local model measured a physics result correctly and then explained it wrongly, twice. Chess is a sharper test of the same problem, because most claims about a position can be checked by a program.

## Tools

| Tool | What it returns |
|---|---|
| `recent_games` | Latest games from Lichess or Chess.com (public APIs, no token) |
| `review_game` | Per-side average centipawn loss; inaccuracies, mistakes and blunders graded by Lichess's winning-chances method; key moments with move played, best move, best line and the facts of the position |
| `analyse_position` | Top engine lines and rule-computed facts for a FEN: hanging pieces, pieces attacked by a cheaper piece, pieces that lose material to a capture sequence (static exchange evaluation with x-rays, en passant and promotion counted), captures that win because every recapture allows mate, discovered attacks and checks, pins to the king and to a more valuable piece, overloaded defenders, checks, mate in one, the mate in one the opponent threatens, material; plus the strategic picture (open files, passed, isolated and doubled pawns, outposts, bishop pair, king cover, development); with `rating`, the moves a human at that rating most likely plays (Maia-1 through lc0, optional) |
| `check_claims` | Verdicts on a commentator's claims (hanging, attacked by a cheaper piece, loses material, overloaded, discovered attack, pinned, mate in one, mate threat, best move, advantage, material, check) and the share that held |
| `my_patterns` | Where the player's mistakes repeat across all games: errors per 40 moves by phase and clock, error kinds, openings, time of day, tilt after a loss, and the report's age |
| `drills` | The player's own worst mistakes as training positions, filterable by error kind, phase or opening, each with the facts and strategy of the position |

The server's instructions tell the model to say only what the tools report and to verify anything else with `check_claims`.

## Measured

- Review of a 39-ply blitz game: 6.5 s with Stockfish 19 at 0.15 s per move, on an AMD Ryzen AI Max+ 392 laptop.
- 55 tests: positions with unambiguous answers (hanging piece, defended piece attacked by a pawn, a defended piece attacked only by a king, pin, back-rank mate, Scholar's mate blunder, claim scoring and more), the faithfulness eval's reply parser, patterns, strategy, Maia, the replay page, the server and the game sources.
- Faithfulness, first run ([report](evals/faithfulness-report.md)): Qwen3.6-35B-A3B commenting on 22 key moments from 5 of my Lichess games. Given the review, 52 of its 67 checkable claims were true (0.776); given only the position, 27 of 41 (0.659). Without the best-move claims, which mostly repeat the move the prompt gave it: 32 of 45 (0.711) against 8 of 21 (0.381). 204 other statements wait for my hand labels.
- Faithfulness, second run (`evals/results/faithfulness-20261129-124518.json`): same model and moments, with the 0.8.1 prompt that asks for all twelve claim types and the 0.8.0 facts, so not comparable with the first run. Given the frozen review, 45 of 61 checkable claims were true (0.738); given the same review with each moment's facts recomputed by today's rules (`grounded_current`), 70 of 92 (0.761); given only the position, 29 of 53 (0.547). Without best-move claims: 27 of 43 (0.628), 48 of 70 (0.686) and 9 of 32 (0.281). The newer facts led the model to make half again as many checkable claims at about the same accuracy; the gap between the two grounded conditions is inside the 95% intervals ([0.616, 0.832] and [0.664, 0.836]).

## Design

[docs/DECISIONS.md](docs/DECISIONS.md) explains each design decision (engine and rules as the only source of facts, the three-valued claim checker, Lichess's winning-chances grading, the engine lifecycle), with trade-offs, known limits and how to check each claim.

## Run

```
python -m venv .venv
.venv\Scripts\pip install -e .
set STOCKFISH_PATH=C:\path\to\stockfish.exe
.venv\Scripts\python -m pytest
jarvis-chess                 # stdio MCP server
jarvis-chess --http          # Streamable HTTP on 127.0.0.1:8772
```

`CHESS_USERNAME` sets the default player for `recent_games`. Requests to Lichess and Chess.com retry rate limits, server errors and dropped connections (2, 4, 8 s, or the server's Retry-After); an unknown username fails at once. The User-Agent is a generic client name; set `CHESS_CONTACT` to add a contact. `my_patterns` and `drills` read the report written by `python -m jarvis_chess.patterns` (below) from `CHESS_PATTERNS`, default `~/.jarvis-chess/patterns.json`; they never run the engine over all games themselves, so they answer at once.

## Patterns across all games

`python -m jarvis_chess.patterns --user <lichess name> --chesscom <chess.com name> --since 2026-07-01 --cache games.json --out patterns.json` reviews every Lichess and Chess.com game a player has (new games only on later runs; Chess.com games get the same opening names as Lichess from the Lichess opening table) and reports where the mistakes repeat: by phase, under clock pressure, by kind (hung piece, missed tactic, spoiled win, allowed or missed mate, missed a line that wins material, allowed a capture or check that wins material, bad capture, pawn push, passive king in the endgame, weakened king cover), by opening, by time of day, after a loss and late in a session. It also picks drills: the player's own worst errors made with time on the clock in a game still open. Stockfish and the rules decide every tag; no language model is involved. First run on my own 307 games (blitz and bullet, July to October 2026, 250,000 nodes a position): about 6 s a game, errors per 40 moves 1.05 in the opening, 4.69 in the middlegame, 2.74 in the endgame. With Chess.com added (589 games, rapid included) the shape holds: 1.08, 4.52 and 2.90.

`python scripts/replay_page.py --out replay.html` builds one self-contained HTML page (no scripts from the network, no server) that replays the frozen eval games on a board, with an evaluation bar, graded moves and, at each key moment, the model's commentary with every structured claim marked true, false or not checkable, plus the facts the rules compute for that position today. It works at phone width and in dark mode.

## Next

- Faithfulness eval, more runs: `scripts/eval_with_local_llm.sh` runs all three conditions as a conductor job (starts and stops the 35B, saves each row, resumes a killed run). A rerun at several seeds would tell whether `grounded_current` really beats `grounded`.
- Faithfulness eval, claim types: since 0.8.1 the eval prompt asks for all twelve types the checker judges (adding `loses_material`, `overloaded`, `discovered_attack` and `mate_threat`; a test keeps prompt and checker in step). The second run above uses it; the first run used the eight-type prompt and is not comparable.
- Faithfulness eval, by hand: label the free-text statements, audit the model's own claim extraction, and run the same frozen set on other models.
- Maia-2 in place of Maia-1: one network for every rating instead of nine bands from 1100 to 1900, and stronger human-move prediction. Maia-1 is wired in now (`analyse_position(..., rating=1500)`; set `MAIA_LC0` and `MAIA_NETS`).
- Put the replay page on my site (the page is built: `scripts/replay_page.py`).

Built with AI assistance (Claude Code), directed and reviewed by Sergio Adan Bermudez.

## Master games and strategic facts

`scripts/master_games.py` builds the "learn from the masters" games on the portfolio chess page: twelve classic games, from Morphy's Opera Game (1858) to Kasparov against Topalov (1999), each chosen for one idea.

- Moves come from the [PGN Mentor](https://www.pgnmentor.com/files.html) player collections and are checked by python-chess. Every move a lesson names must be in the game at that point, or the build fails. The exact games used are in `data/master-games.pgn`.
- Stockfish evaluates every position, with two lines each. The key moments are found, not chosen: a sacrifice that still leaves the mover down material after its next move while the evaluation holds; an only move, where the next best gives away a large share of the winning chances; and the losing side's turning point.
- `src/jarvis_chess/strategy.py` computes the positional facts a coach talks about, from the board alone: open and half-open files with rooks on them, passed, isolated and doubled pawns, outposts, pieces deep in enemy territory that no pawn can attack, the bishop pair, development and king cover. `ideas(board, move)` names what a move changed, for example "Nd3 gives Black a knight deep in the enemy camp on d3, where no enemy pawn can ever attack it". As everywhere here, the language model never decides a fact.
