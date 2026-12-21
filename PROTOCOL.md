# Experiment protocol (rules set before testing)

1. Fake money only. dry_run stays true. No exchange API keys anywhere.
2. Development period 2020-01-01 to 2024-12-31. Final exam 2025-01-01 to 2026-12-21, at most once per strategy and at most 3 strategies.
3. At most 20 ideas and 5 settings per idea. No hyperopt. Settings chosen by reasoning before seeing results.
4. Long-only spot, daily or hourly, few trades, at most 5 settings.
5. Development pass rule: compounded total above 0, worst year no worse than -25%, profitable in at least 3 of 5 years, beats the benchmark's worst drawdown or total, and neighbouring settings also profitable.
6. Fees always on. No lookahead. freqtrade lookahead-analysis on anything that passes.
7. Stop when an idea passes and uses its final exam, 20 ideas are used, 6 hours pass, or the user says stop.
8. Every backtest is logged in trials_log.md. Lines are never deleted.

The search stopped after idea 1 passed and used its final exam. Later tests (tuning, shorts, Fear and Greed, scaling in) were one-time exceptions approved by the user, each with its rule and pass test written in trials_log.md before running.
