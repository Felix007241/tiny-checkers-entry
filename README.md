[![make.fun · tiny-checkers-01-run-20261201](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/Felix007241/tiny-checkers-entry/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/Felix007241/tiny-checkers-entry/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)

# Tiny Checkers Engine

A checkers engine (8x8 English draughts) in one Python file of 3,865 bytes,
for the [make.fun](https://make.fun/bounty/tiny-checkers-01-run-20261201?ref=4b827v23)
tiny-checkers-01-run-20261201 bounty. It plays up to 24 games against the
house ladder through the env at `MAKEFUN_ENV_URL`.

## How it works

- **Rules**: OpenSpiel English draughts — compulsory captures with free
  choice, multi-jumps with the same piece, crowning ends the move, kings
  move one square in all four diagonal directions, no move loses.
- **Search**: negamax alpha-beta, iterative deepening to a fixed node
  budget (16,000 nodes a move, never a clock, so replays play the same
  moves), a transposition table with exact/lower/upper bounds, and
  capture quiescence — the search runs on through every forced capture.
- **Ordering**: transposition-table move first, then captures (most pieces
  taken first).
- **Evaluation**: material (man 100, king 200) plus piece-square terms —
  advancement and centralisation for men, centralisation for kings, and a
  bonus for keeping men on the back rank.
- **Protocol**: `POST /game` serves the game in play, `POST /move` sends a
  move as the squares the piece stands on (`c3d4`, `a3c5e7`); a lone legal
  move is played at once. Deterministic: no clock, no unseeded randomness.

## Tests

Move generation was checked against an independently written reference:
perft from the start is 7 / 49 / 302 / 1469 at depths 1–4, with zero
differing move lists across all positions after two plies. In games
from the kit's three-move ballots it beat a random mover 20–0 and a
greedy capture-first mover 18–2, at about 0.13 s a move. Against
fixed-depth alpha-beta opponents with the same evaluation it went
5–7–0 vs depth 4, 2–9–1 vs depth 6 (both at 8,000 nodes a move) and
1–6–1 vs depth 8 (at 16,000 nodes a move).

## Run it

```sh
MAKEFUN_ENV_URL=http://localhost:PORT python3 main.py
```

Python 3.13, standard library only. `main.py` is the whole engine: it
reads no other file.
