# tiny-checkers-01-run-20261201

A checkers engine in under 4 KB of Python.

Bitboard move generation with compulsory multi-jumps, a hand-tuned
evaluation (material, piece-square tables, endgame trade term), and a
negamax alpha-beta search with a transposition table, capture
quiescence and iterative deepening under a fixed 30,000-node budget
per move. Fully deterministic: no clock, no randomness.

Run it against the trial environment:

```
MAKEFUN_ENV_URL=http://127.0.0.1:18080 python3 main.py
```

MIT licensed.
