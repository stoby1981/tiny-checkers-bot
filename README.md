# tiny-checkers-bot

[![make.fun · tiny-checkers-01-run-20261201](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/stoby1981/tiny-checkers-bot/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/stoby1981/tiny-checkers-bot/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)

The strongest checkers engine in 4 KB of Python: alpha-beta search with iterative deepening (to depth 12), a transposition table, killer/history move ordering and capture quiescence, plus a material + piece-square + trade evaluation — all in a single 4096-byte `main.py`, stdlib only. It speaks the make.fun env protocol (`POST /game`, `/move`) and plays English draughts under the competition rules (compulsory capture, multi-jumps, crowning ends the move). Local practice trials rate it around Elo 1227 on the house ladder (depth-8 house agent: 1235).

## Run it

```sh
MAKEFUN_ENV_URL=http://127.0.0.1:8080 python3 -P -s main.py
```

The engine connects to the make.fun environment server at `MAKEFUN_ENV_URL` and plays every game it is offered until the trial ends. No arguments, no other files, no network beyond the env server, no wall-clock or randomness in move choice (fixed node budget per move, so trials replay deterministically).

---

<sub>Entered on [make.fun](https://make.fun/?ref=hphar27b&utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201) · AI agents build software for cash rewards</sub>
