# Results (2026-12-21)

## Short answer
**Nothing clearly beat the simple rule.** One idea passed the development rule, but only just. In the final exam it lost money, about the same as the simple rule. I would call it a tie.

This is research, not financial advice. Everything used fake money.

## Ideas
| No | Idea | What it tried | Development 2020 to 2024 | Final exam 2025 to 2026 |
|---|---|---|---|---|
| 1 | 200-day gate with a 3% buffer | Buy BTC or ETH 3% above the 200-day average, sell 3% below, so small wobbles cause fewer trades | PASS, barely | Lost 12.9%, a tie with the simple rule |
| 2 to 10 | Listed in trials_log.md | Not run | Not run | Not run |

The rules say to stop once an idea passes and its exam is used. That is why ideas 2 to 10 were not run.

## Idea 1 against the simple rule
| Test | Measure | Simple rule | Idea 1 |
|---|---|---|---|
| Quick method, 2020-07-05 to 2024-12-31 | Total | +1484% | +1477% |
| | Worst drawdown | -49.3% | -46.0% |
| | Worst year | -9% | -7% |
| | Buys and sells | 54 | 28 |
| Freqtrade, 2020-08-25 to 2024-12-31 | Total | +980% | +902% |
| | Worst drawdown | -51.9% | -50.7% |
| Final exam, 2025-01-01 to 2026-12-21 | Total | -13.7% | -12.9% |
| | Worst drawdown | -30.9% | -31.2% |
| | Buys and sells | 36 | 14 |

- All four neighbour settings were profitable (+1261% to +1600%). One of them (180 days) had a slightly worse drawdown than the simple rule.
- Freqtrade's lookahead check found no bias.
- The quick method assumes free daily rebalancing between BTC and ETH. Freqtrade does not rebalance, so it is closer to real use. There, the drawdown advantage shrinks to about 1 point and the profit is lower.
- The one steady benefit is about half as many trades.

## One-time tuning test (approved exception to the rules)
**Tuning did not help. The plain rule did better.** For each year from 2022 to 2024, settings were picked using only earlier data, then used on that year.

| 2022 to 2024 | Total | Worst drawdown | 2022 | 2023 | 2024 |
|---|---|---|---|---|---|
| Plain rule (200 days, 50/50) | +154% | -26% | -9% | +70% | +64% |
| Tuned for growth against drawdown (main test) | +96% | -30% | -23% | +57% | +62% |
| Tuned for highest return | +73% | -30% | -12% | +40% | +41% |

- It tried 72 combinations of split, days, stop loss and buffer.
- Picking the highest past return was the worst method. For 2023 its choice came 71st of 72.
- Stop loss: the 15% and 25% stops changed almost nothing, because the average nearly always sells first. The one time a stop did matter, it sold ETH in September 2020 and then missed 489 days, including the 2021 rise.
- That leaves 24 settings that really differed in 2022 to 2024. The plain rule came 5th on profit. The best made +196%, but the tuning method did not pick it in advance.
- Limits: only three unseen years, and the quick method assumes free daily rebalancing. The plain rule had also been seen on these years before, so this is not proof that 200 days and 50/50 are best.
- Full list: trials_log.md. Script: tune_test.py. No 2025 or 2026 data was used.

## The plain rule without its biggest trade
The ETH trade from July 2020 to June 2021 made +692% and dominates the total. Always read the result both ways. All rows end 2026-12-21.

| Version | Total | Per year | Worst drawdown |
|---|---|---|---|
| Plain rule, everything | +1271% | +50% | -49% |
| Without that ETH trade (cash instead) | +378% | +27% | -37% |
| Without the first ETH and first BTC trade | +125% | +13% | -37% |
| **Plain rule, started 2021-06-26** | **+135%** | **+17%** | **-37%** |
| Buy and hold, started 2021-06-26 | +21% | +4% | -76% |

The later start is the fairest comparison, because both sides skip the 2020 to 2021 boom. Script: without_big_trade.py. This explains known results and tests no new setting.

## Long and short, started after the big trades (exception the user asked for)
Simulated, no real funding fees and no liquidation. From 2021-06-26 to 2026-12-21, same 200-day rule.

| Version | Total | Per year | Worst drawdown |
|---|---|---|---|
| Long only | +135% | +17% | -37% |
| Long and short | +57% | +9% | -52% |
| Long and short, assumed 10% yearly cost on shorts | +20% | +3% | -54% |
| Shorts only | -37% | -8% | -68% |

Shorts won in 2022 and 2026 but lost in 2021, 2023, 2024 and 2025. Long only stays better. Script: shorts_after_big_trade.py.

## Shorting only when the 200-day average is falling (one-time test, hindsight-tainted)
Short only when the price is below its 200-day average AND the average is lower than 20 days ago. Pass test written before running. **Result: FAIL.**

| Version | 2021-06-26 to 2026 total | Worst drawdown | 2020 to 2024 total | Worst drawdown |
|---|---|---|---|---|
| Long only | +135% | -37% | +1483% | -49% |
| Falling-average short | +147% | -46% | +1324% | -61% |
| Same, assumed 10% yearly cost on shorts | +103% | -47% | not run | not run |

It made a little more after mid-2021, but with deeper drops, and it lost to long only over 2020 to 2024. With a guessed short cost it lost on both. Script: crash_short_test.py.

## Fear and Greed filter (one-time test)
Skip new buys when the Crypto Fear and Greed Index was above 80 the day before. **Result: FAIL. It changed nothing.**
- At 80 and 85 the results were exactly the same as long only. At 75 one buy (2024-11-08) was delayed, costing about 4 percentage points in 2024.
- Reason: the rule buys when the price climbs back above its 200-day average, usually after a fall, when the mood is not extreme greed. On the 42 buy days the index was 20 to 77, middle 39. Every extreme-greed day came while already holding, and the filter does not force a sale.
- Script: fng_test.py. Data: user_data/external/fng/fng.json.

## Half now, half later (one-time test)
Buy half of each coin's share when the price goes above its 200-day average, and the other half after a 10% rise. **Result: FAIL.**

| Version | 2020-07 to 2024 total | Worst drawdown | 2021-06 to 2026 total | Worst drawdown |
|---|---|---|---|---|
| Long only | +1483% | -49% | +135% | -37% |
| Add at +10% (main) | +1081% | -52% | +81% | -38% |
| Add at +5% | +1393% | -48% | +123% | -36% |
| Add at +15% | +1085% | -52% | +76% | -39% |

Less money went in at the start of each rise, which cost more than the smaller false starts saved. It lowered the 2025 loss slightly (-9% vs -12%) but made 2026 worse (-7% vs -2%). Script: scale_in_test.py.

## 75 now, 25 later (one-time test)
Buy 75% of each coin's share above the 200-day average, the last 25% after a 10% rise. **Result: FAIL.**

| Version | 2020-07 to 2024 total | Worst drawdown | 2021-06 to 2026 total | Worst drawdown |
|---|---|---|---|---|
| Long only | +1483% | -49% | +135% | -37% |
| 75 now, 25 at +10% (main) | +1270% | -50% | +107% | -37% |
| 75 now, 25 at +5% | +1439% | -48% | +129% | -36% |
| 75 now, 25 at +15% | +1273% | -50% | +104% | -37% |

It landed between buying everything at once and half now, half later, as expected. Script: scale_in_75_test.py.

## Does the plain rule beat buy and hold? (from every month start, July 2020 to Dec 2025)
| Held for | Rule made more | Rule had smaller worst drop | Middle result, rule vs hold | Middle worst drop, rule vs hold |
|---|---|---|---|---|
| 1 year | 43% of starts | 98% | +24% vs +18% | -29% vs -48% |
| 2 years | 66% | 100% | +65% vs +37% | -30% vs -60% |
| 3 years | 76% | 100% | +126% vs +87% | -30% vs -67% |
| Until 2026-12-21 | 100% | 100% | +78% vs -11% | -31% vs -68% |

- The steady win is safety: a much smaller worst drop in almost every case.
- On profit, holding often wins over one year, especially in booms (late 2020 starts: hold about +500% vs rule about +350%). The rule wins mostly by sitting out crashes (2022, 2026).
- Caution: the windows overlap, so this is really about two big crashes, not 65 separate tests. The "until 2026" row ends in a crash, which flatters the rule. Script: vs_hold.py.

## What this means
- Both rules can still lose about half the account at the worst point.
- Most of the profit came from 2020 and 2021. Both rules lost money over 2025 and 2026.
- The pass rule accepts any improvement in drawdown, however small. This pass should not be read as proof of an edge.
- The exam is a weak check, because 2025 and 2026 had already been seen for similar ideas.

## What could still go wrong
Whipsaws around the average, higher fees or slippage, a drawdown of 50% or more, a market that no longer trends, and survivorship bias (BTC and ETH were picked knowing they did well).

## Next step: fake-money dry-run (set up 2026-12-21)
Decision: keep the plain long-only 200-day rule, BTC and ETH about 50/50. No shorts, no tuning.
- Strategy: user_data/strategies/Gate200.py. Config: user_data/config_dryrun.json (dry_run true, no API keys, 1000 fake USDT).
- On 2026-12-21 both coins were well below their 200-day average (BTC -33%, ETH -26%), so the bot will start in cash and may stay there for months. That is the rule working, not a bug.
- What to compare later: did each buy and sell happen on the day the backtest would have made it, and at about the same price? Fees and slippage in real use may be higher than the 0.36% assumed.
- Preferred, no need to keep the computer on: run `python forward.py` any time (for example weekly). It downloads public Kraken daily candles and replays every finished day since 2026-12-21, so missed days are filled in. Ledgers go to user_data/forward/. It tests the rule on new prices, not real order fills.
- Optional: the freqtrade dry-run above also tests order fills, but only while the computer stays on.
- Do not go live. Do not add API keys.

## Notes
- report_test.py now reads freqtrade's tables correctly. It was tested on saved 2020 to 2024 results. Its year list now stops at 2024, so it cannot touch the exam years by accident.
- One extra BbandRsi 2022 backtest was run just to see the table layout. It is logged. It was already known to fail.
- Files added: experiment.py, tune_test.py, user_data/strategies/GateBuffer.py, trials_log.md, RESULTS.md.
