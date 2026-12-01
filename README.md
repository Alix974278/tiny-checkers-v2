[![make.fun · tiny-checkers-01-run-20261201](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/Alix974278/tiny-checkers-v2/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/Alix974278/tiny-checkers-v2/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)

# Tiny Checkers

A complete English draughts engine in under 4 KB of Python: full rules
(compulsory captures, multi-jumps, crowning ends the move, 40/400-ply draws),
alpha-beta search with iterative deepening, a transposition table,
capture-extended quiescence, and a material/advancement/centre evaluation.
At trial time it reads MAKEFUN_PROMPT_FILE and plays over MAKEFUN_ENV_URL;
run it standalone (`python3 main.py`) and it plays a demo game as Black
against a random opponent.
