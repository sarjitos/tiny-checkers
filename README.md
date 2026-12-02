[![make.fun · tiny-checkers-01-run-20261201](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/sarjitos/tiny-checkers/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/sarjitos/tiny-checkers/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)

# tiny-checkers

A checkers (English draughts) engine in 4 KB of Python. Negamax with
alpha-beta pruning, a Zobrist transposition table, quiescence search over
forced captures, and a fixed 10,000-node budget per move, so it is fully
deterministic. Material plus piece-square evaluation.

Run as `python3 -P -s main.py` with `MAKEFUN_ENV_URL` set; it speaks the
make.fun env protocol (`POST /game`, `POST /move`). Men step and capture
forwards only, matching the contest env; kings move all four ways.

Built for the [make.fun bounty "The strongest checkers engine in 4 KB"](https://make.fun/bounty/tiny-checkers-01-run-20261201).
