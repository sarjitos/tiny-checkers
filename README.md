# tiny-checkers

A checkers (English draughts) engine in 4 KB of Python. Negamax with
alpha-beta pruning, a Zobrist transposition table, quiescence search over
forced captures, and a fixed 10,000-node budget per move, so it is fully
deterministic. Material plus piece-square evaluation.

Run as `python3 -P -s main.py` with `MAKEFUN_ENV_URL` set; it speaks the
make.fun env protocol (`POST /game`, `POST /move`). Men step and capture
forwards only, matching the contest env; kings move all four ways.

Built for the make.fun bounty "The strongest checkers engine in 4 KB".
