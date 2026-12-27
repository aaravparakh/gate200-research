# Trials log
One line per backtest. Failures included. Never delete lines.

## Plan written BEFORE any results (2026-12-21)
- Ideas are run in this order. The first one that passes the development rule gets the final exam, then the search stops.
- Each idea has one main setting, chosen by reasoning, and up to 4 neighbour settings. Only the main setting can pass. Neighbours only check stability: every one must be profitable in total. I will not swap to a neighbour because it did better.
- Daily data, 0.36% cost on every buy and sell, decision at the daily close, held from the next day. Same method as gate.py.
- Window 2020-07-05 to 2024-12-31 (same start as the benchmark). 2020 is a partial year.
- The benchmark is recalculated on this same window, so the comparison is fair.
- "Return/risk" (yearly growth divided by worst drawdown) is information only. It is not part of the pass rule.

| No | Idea | Reason | Main setting | Neighbours |
|---|---|---|---|---|
| 1 | Gate with buffer: buy 3% above the 200-day average, sell 3% below | fewer whipsaws and fees | 200, 3% | 200/2%, 200/4%, 180/3%, 220/3% |
| 2 | Coin AND BTC both above 200-day average | BTC leads the market | 200 | 180, 190, 210, 220 |
| 3 | Above 200-day average AND the average is rising over 20 days | avoid rallies in a falling trend | 200, 20 | 200/10, 200/30, 180/20, 220/20 |
| 4 | 50-day average above 200-day average | slower, fewer trades | 50, 200 | 40/200, 60/200, 50/180, 50/220 |
| 5 | Buy a new 55-day closing high, sell a new 20-day closing low | classic slow breakout | 55, 20 | 45/20, 65/20, 55/15, 55/25 |
| 6 | Hold while the 90-day return is positive | simple momentum | 90 | 70, 80, 100, 110 |
| 7 | Hold the 2 strongest of BTC ETH XRP LTC (90-day return), only if positive, reviewed weekly | strength rotation | 90, top 2 | 70, 80, 100, 110 |
| 8 | Benchmark gate, smaller position when volatility is high | direct risk control | 200, target 60% yearly, 30 days | target 50%, 70%, vol days 20, 40 |
| 9 | Benchmark gate, checked only once a week | fewer whipsaws | 200, Sunday close | Tue, Wed, Thu, Fri |
| 10 | Benchmark gate spread over BTC ETH XRP LTC | diversification | 200 | 180, 190, 210, 220 |
Ideas 11 to 20 are only written if all ten fail.

## Backtests
- [tool check] BbandRsi 1h, already known failure, run once only to see the output layout. 2022-01-01 to 2022-12-31: profit -33.08%, trades 125, drawdown 44.58%.
- [reader check] report_test.py reader tested on already saved text for 2020 to 2024. No new backtests.
- [benchmark] (200,) 2020-07-05 to 2024-12-31: profit +1483.5%, trades 54, drawdown -49.3%, return/risk 1.72, average invested 64%. 2020:+227% 2021:+90% 2022:-9% 2023:+70% 2024:+64%
- [idea 1 gate with 3% buffer, main] (200, 0.03) 2020-07-05 to 2024-12-31: profit +1476.8%, trades 28, drawdown -46.0%, return/risk 1.84, average invested 64%. 2020:+227% 2021:+129% 2022:-7% 2023:+59% 2024:+42%
- [idea 1 gate with 3% buffer, neighbour] (200, 0.02) 2020-07-05 to 2024-12-31: profit +1600.0%, trades 30, drawdown -46.0%, return/risk 1.91, average invested 64%. 2020:+227% 2021:+123% 2022:-7% 2023:+69% 2024:+48%
- [idea 1 gate with 3% buffer, neighbour] (200, 0.04) 2020-07-05 to 2024-12-31: profit +1340.6%, trades 26, drawdown -47.3%, return/risk 1.71, average invested 64%. 2020:+227% 2021:+120% 2022:-7% 2023:+53% 2024:+41%
- [idea 1 gate with 3% buffer, neighbour] (180, 0.03) 2020-07-05 to 2024-12-31: profit +1279.9%, trades 32, drawdown -49.5%, return/risk 1.60, average invested 63%. 2020:+225% 2021:+111% 2022:-13% 2023:+56% 2024:+48%
- [idea 1 gate with 3% buffer, neighbour] (220, 0.03) 2020-07-05 to 2024-12-31: profit +1260.8%, trades 24, drawdown -47.1%, return/risk 1.67, average invested 64%. 2020:+173% 2021:+135% 2022:-10% 2023:+59% 2024:+48%
- [verdict] idea 1: PASS development
- [freqtrade check, idea 1] GateBuffer 200, 3%, fee 0.36%, 2020-08-25 to 2024-12-31 (freqtrade needs 250 days of history first): profit +901.6%, round-trip trades 15, wallet drawdown -50.7%. Quick method on the same dates: +929%, drawdown -46.0%.
- [freqtrade check, benchmark] plain 200-day gate, same settings and dates: profit +980.03%, round-trip trades 28, wallet drawdown -51.85%. Quick method on the same dates: +933%, drawdown -49.3%.
- [lookahead check, idea 1] freqtrade lookahead-analysis on 2020 to 2024: no bias found, 13 signals checked.
- [exam reference, benchmark] (200,) 2025-01-01 to 2026-12-21: profit -13.7%, trades 36, drawdown -30.9%, return/risk -0.23, average invested 42%. 2025:-12% 2026:-2%
- [FINAL EXAM idea 1] (200, 0.03) 2025-01-01 to 2026-12-21: profit -12.9%, trades 14, drawdown -31.2%, return/risk -0.22, average invested 41%. 2025:-5% 2026:-8%
- [stop] Idea 1 passed development and its final exam is used, so the search stops (stop rule 7). Ideas 2 to 10 were never run. Final exams used: 1 of 3.

## One-time tuning test, plan written BEFORE any results (2026-12-21)
- Exception: the user approved this in chat. It goes against the CLAUDE.md rules on searching for settings, on 5 variants per idea and on stopping. All other rules stay.
- 72 combinations: BTC share 25%, 50%, 75%. Average 100, 150, 200, 250 days. Stop loss none, 15%, 25%. Buffer 0%, 3%.
- Stop loss is measured from the entry close and checked at the daily close. After a stop, stay in cash until the close is below the average, then wait for a new buy signal.
- Tuning goal: best yearly growth divided by worst drawdown on past data only, starting 2020-08-25 (first date with a 250-day average).
- Pick on data to end of 2021 and use in 2022. Pick on data to end of 2022 and use in 2023. Pick on data to end of 2023 and use in 2024.
- Tuning "helps" only if the joined unseen years 2022 to 2024 beat the plain rule (200 days, 50/50, no stop, no buffer) on BOTH total and return/risk.
- Information only: the same test picking by highest past return, and where the picks rank among all 72.
- One run. No new settings afterwards. No 2025 or 2026 data. No final exam used.
- [tuning grid] BTC 25%/ETH 75%, 100 days, stop none, buffer 0%. 2020-08-25 to 2024-12-31: profit +370.8%, trades 136, drawdown -66.6%, return/risk 0.64. 2020:+73% 2021:+149% 2022:-42% 2023:+52% 2024:+24% | 2022 to 2024 only: +9.4%, drawdown -48.3%, return/risk 0.06
- [tuning grid] BTC 25%/ETH 75%, 100 days, stop none, buffer 3%. 2020-08-25 to 2024-12-31: profit +521.4%, trades 46, drawdown -65.7%, return/risk 0.79. 2020:+97% 2021:+172% 2022:-44% 2023:+48% 2024:+40% | 2022 to 2024 only: +16.2%, drawdown -47.3%, return/risk 0.11
- [tuning grid] BTC 25%/ETH 75%, 100 days, stop 15%, buffer 0%. 2020-08-25 to 2024-12-31: profit +370.8%, trades 136, drawdown -66.6%, return/risk 0.64. 2020:+73% 2021:+149% 2022:-42% 2023:+52% 2024:+24% | 2022 to 2024 only: +9.4%, drawdown -48.3%, return/risk 0.06
- [tuning grid] BTC 25%/ETH 75%, 100 days, stop 15%, buffer 3%. 2020-08-25 to 2024-12-31: profit +521.4%, trades 46, drawdown -65.7%, return/risk 0.79. 2020:+97% 2021:+172% 2022:-44% 2023:+48% 2024:+40% | 2022 to 2024 only: +16.2%, drawdown -47.3%, return/risk 0.11
- [tuning grid] BTC 25%/ETH 75%, 100 days, stop 25%, buffer 0%. 2020-08-25 to 2024-12-31: profit +370.8%, trades 136, drawdown -66.6%, return/risk 0.64. 2020:+73% 2021:+149% 2022:-42% 2023:+52% 2024:+24% | 2022 to 2024 only: +9.4%, drawdown -48.3%, return/risk 0.06
- [tuning grid] BTC 25%/ETH 75%, 100 days, stop 25%, buffer 3%. 2020-08-25 to 2024-12-31: profit +521.4%, trades 46, drawdown -65.7%, return/risk 0.79. 2020:+97% 2021:+172% 2022:-44% 2023:+48% 2024:+40% | 2022 to 2024 only: +16.2%, drawdown -47.3%, return/risk 0.11
- [tuning grid] BTC 25%/ETH 75%, 150 days, stop none, buffer 0%. 2020-08-25 to 2024-12-31: profit +932.6%, trades 70, drawdown -57.6%, return/risk 1.23. 2020:+97% 2021:+134% 2022:-16% 2023:+69% 2024:+58% | 2022 to 2024 only: +124.2%, drawdown -27.4%, return/risk 1.13
- [tuning grid] BTC 25%/ETH 75%, 150 days, stop none, buffer 3%. 2020-08-25 to 2024-12-31: profit +1029.8%, trades 30, drawdown -46.9%, return/risk 1.59. 2020:+97% 2021:+213% 2022:-11% 2023:+43% 2024:+45% | 2022 to 2024 only: +83.3%, drawdown -31.3%, return/risk 0.72
- [tuning grid] BTC 25%/ETH 75%, 150 days, stop 15%, buffer 0%. 2020-08-25 to 2024-12-31: profit +932.6%, trades 70, drawdown -57.6%, return/risk 1.23. 2020:+97% 2021:+134% 2022:-16% 2023:+69% 2024:+58% | 2022 to 2024 only: +124.2%, drawdown -27.4%, return/risk 1.13
- [tuning grid] BTC 25%/ETH 75%, 150 days, stop 15%, buffer 3%. 2020-08-25 to 2024-12-31: profit +1029.8%, trades 30, drawdown -46.9%, return/risk 1.59. 2020:+97% 2021:+213% 2022:-11% 2023:+43% 2024:+45% | 2022 to 2024 only: +83.3%, drawdown -31.3%, return/risk 0.72
- [tuning grid] BTC 25%/ETH 75%, 150 days, stop 25%, buffer 0%. 2020-08-25 to 2024-12-31: profit +932.6%, trades 70, drawdown -57.6%, return/risk 1.23. 2020:+97% 2021:+134% 2022:-16% 2023:+69% 2024:+58% | 2022 to 2024 only: +124.2%, drawdown -27.4%, return/risk 1.13
- [tuning grid] BTC 25%/ETH 75%, 150 days, stop 25%, buffer 3%. 2020-08-25 to 2024-12-31: profit +1029.8%, trades 30, drawdown -46.9%, return/risk 1.59. 2020:+97% 2021:+213% 2022:-11% 2023:+43% 2024:+45% | 2022 to 2024 only: +83.3%, drawdown -31.3%, return/risk 0.72
- [tuning grid] BTC 25%/ETH 75%, 200 days, stop none, buffer 0%. 2020-08-25 to 2024-12-31: profit +1113.1%, trades 54, drawdown -53.0%, return/risk 1.46. 2020:+97% 2021:+185% 2022:-13% 2023:+59% 2024:+56% | 2022 to 2024 only: +115.3%, drawdown -26.2%, return/risk 1.11
- [tuning grid] BTC 25%/ETH 75%, 200 days, stop none, buffer 3%. 2020-08-25 to 2024-12-31: profit +1008.7%, trades 28, drawdown -51.9%, return/risk 1.42. 2020:+97% 2021:+209% 2022:-10% 2023:+51% 2024:+35% | 2022 to 2024 only: +82.2%, drawdown -33.4%, return/risk 0.66
- [tuning grid] BTC 25%/ETH 75%, 200 days, stop 15%, buffer 0%. 2020-08-25 to 2024-12-31: profit +1113.1%, trades 54, drawdown -53.0%, return/risk 1.46. 2020:+97% 2021:+185% 2022:-13% 2023:+59% 2024:+56% | 2022 to 2024 only: +115.3%, drawdown -26.2%, return/risk 1.11
- [tuning grid] BTC 25%/ETH 75%, 200 days, stop 15%, buffer 3%. 2020-08-25 to 2024-12-31: profit +1008.7%, trades 28, drawdown -51.9%, return/risk 1.42. 2020:+97% 2021:+209% 2022:-10% 2023:+51% 2024:+35% | 2022 to 2024 only: +82.2%, drawdown -33.4%, return/risk 0.66
- [tuning grid] BTC 25%/ETH 75%, 200 days, stop 25%, buffer 0%. 2020-08-25 to 2024-12-31: profit +1113.1%, trades 54, drawdown -53.0%, return/risk 1.46. 2020:+97% 2021:+185% 2022:-13% 2023:+59% 2024:+56% | 2022 to 2024 only: +115.3%, drawdown -26.2%, return/risk 1.11
- [tuning grid] BTC 25%/ETH 75%, 200 days, stop 25%, buffer 3%. 2020-08-25 to 2024-12-31: profit +1008.7%, trades 28, drawdown -51.9%, return/risk 1.42. 2020:+97% 2021:+209% 2022:-10% 2023:+51% 2024:+35% | 2022 to 2024 only: +82.2%, drawdown -33.4%, return/risk 0.66
- [tuning grid] BTC 25%/ETH 75%, 250 days, stop none, buffer 0%. 2020-08-25 to 2024-12-31: profit +1005.2%, trades 66, drawdown -54.2%, return/risk 1.36. 2020:+97% 2021:+233% 2022:-18% 2023:+40% 2024:+46% | 2022 to 2024 only: +67.9%, drawdown -29.1%, return/risk 0.65
- [tuning grid] BTC 25%/ETH 75%, 250 days, stop none, buffer 3%. 2020-08-25 to 2024-12-31: profit +1062.0%, trades 28, drawdown -53.8%, return/risk 1.40. 2020:+97% 2021:+239% 2022:-12% 2023:+40% 2024:+41% | 2022 to 2024 only: +73.3%, drawdown -29.7%, return/risk 0.68
- [tuning grid] BTC 25%/ETH 75%, 250 days, stop 15%, buffer 0%. 2020-08-25 to 2024-12-31: profit +102.3%, trades 66, drawdown -32.5%, return/risk 0.54. 2020:+9% 2021:-1% 2022:-8% 2023:+40% 2024:+46% | 2022 to 2024 only: +87.5%, drawdown -29.1%, return/risk 0.80
- [tuning grid] BTC 25%/ETH 75%, 250 days, stop 15%, buffer 3%. 2020-08-25 to 2024-12-31: profit +113.2%, trades 28, drawdown -29.7%, return/risk 0.64. 2020:+9% 2021:+1% 2022:-2% 2023:+40% 2024:+41% | 2022 to 2024 only: +93.6%, drawdown -29.7%, return/risk 0.83
- [tuning grid] BTC 25%/ETH 75%, 250 days, stop 25%, buffer 0%. 2020-08-25 to 2024-12-31: profit +1005.2%, trades 66, drawdown -54.2%, return/risk 1.36. 2020:+97% 2021:+233% 2022:-18% 2023:+40% 2024:+46% | 2022 to 2024 only: +67.9%, drawdown -29.1%, return/risk 0.65
- [tuning grid] BTC 25%/ETH 75%, 250 days, stop 25%, buffer 3%. 2020-08-25 to 2024-12-31: profit +1062.0%, trades 28, drawdown -53.8%, return/risk 1.40. 2020:+97% 2021:+239% 2022:-12% 2023:+40% 2024:+41% | 2022 to 2024 only: +73.3%, drawdown -29.7%, return/risk 0.68
- [tuning grid] BTC 50%/ETH 50%, 100 days, stop none, buffer 0%. 2020-08-25 to 2024-12-31: profit +494.4%, trades 136, drawdown -55.3%, return/risk 0.91. 2020:+87% 2021:+126% 2022:-36% 2023:+61% 2024:+36% | 2022 to 2024 only: +40.4%, drawdown -42.2%, return/risk 0.28
- [tuning grid] BTC 50%/ETH 50%, 100 days, stop none, buffer 3%. 2020-08-25 to 2024-12-31: profit +774.2%, trades 46, drawdown -52.7%, return/risk 1.22. 2020:+113% 2021:+146% 2022:-34% 2023:+58% 2024:+60% | 2022 to 2024 only: +66.6%, drawdown -37.8%, return/risk 0.49
- [tuning grid] BTC 50%/ETH 50%, 100 days, stop 15%, buffer 0%. 2020-08-25 to 2024-12-31: profit +494.4%, trades 136, drawdown -55.3%, return/risk 0.91. 2020:+87% 2021:+126% 2022:-36% 2023:+61% 2024:+36% | 2022 to 2024 only: +40.4%, drawdown -42.2%, return/risk 0.28
- [tuning grid] BTC 50%/ETH 50%, 100 days, stop 15%, buffer 3%. 2020-08-25 to 2024-12-31: profit +774.2%, trades 46, drawdown -52.7%, return/risk 1.22. 2020:+113% 2021:+146% 2022:-34% 2023:+58% 2024:+60% | 2022 to 2024 only: +66.6%, drawdown -37.8%, return/risk 0.49
- [tuning grid] BTC 50%/ETH 50%, 100 days, stop 25%, buffer 0%. 2020-08-25 to 2024-12-31: profit +494.4%, trades 136, drawdown -55.3%, return/risk 0.91. 2020:+87% 2021:+126% 2022:-36% 2023:+61% 2024:+36% | 2022 to 2024 only: +40.4%, drawdown -42.2%, return/risk 0.28
- [tuning grid] BTC 50%/ETH 50%, 100 days, stop 25%, buffer 3%. 2020-08-25 to 2024-12-31: profit +774.2%, trades 46, drawdown -52.7%, return/risk 1.22. 2020:+113% 2021:+146% 2022:-34% 2023:+58% 2024:+60% | 2022 to 2024 only: +66.6%, drawdown -37.8%, return/risk 0.49
- [tuning grid] BTC 50%/ETH 50%, 150 days, stop none, buffer 0%. 2020-08-25 to 2024-12-31: profit +1015.9%, trades 70, drawdown -50.8%, return/risk 1.46. 2020:+113% 2021:+102% 2022:-14% 2023:+76% 2024:+70% | 2022 to 2024 only: +158.7%, drawdown -26.3%, return/risk 1.41
- [tuning grid] BTC 50%/ETH 50%, 150 days, stop none, buffer 3%. 2020-08-25 to 2024-12-31: profit +1101.2%, trades 30, drawdown -40.6%, return/risk 1.90. 2020:+113% 2021:+151% 2022:-8% 2023:+57% 2024:+54% | 2022 to 2024 only: +124.1%, drawdown -30.5%, return/risk 1.01
- [tuning grid] BTC 50%/ETH 50%, 150 days, stop 15%, buffer 0%. 2020-08-25 to 2024-12-31: profit +1015.9%, trades 70, drawdown -50.8%, return/risk 1.46. 2020:+113% 2021:+102% 2022:-14% 2023:+76% 2024:+70% | 2022 to 2024 only: +158.7%, drawdown -26.3%, return/risk 1.41
- [tuning grid] BTC 50%/ETH 50%, 150 days, stop 15%, buffer 3%. 2020-08-25 to 2024-12-31: profit +1101.2%, trades 30, drawdown -40.6%, return/risk 1.90. 2020:+113% 2021:+151% 2022:-8% 2023:+57% 2024:+54% | 2022 to 2024 only: +124.1%, drawdown -30.5%, return/risk 1.01
- [tuning grid] BTC 50%/ETH 50%, 150 days, stop 25%, buffer 0%. 2020-08-25 to 2024-12-31: profit +1015.9%, trades 70, drawdown -50.8%, return/risk 1.46. 2020:+113% 2021:+102% 2022:-14% 2023:+76% 2024:+70% | 2022 to 2024 only: +158.7%, drawdown -26.3%, return/risk 1.41
- [tuning grid] BTC 50%/ETH 50%, 150 days, stop 25%, buffer 3%. 2020-08-25 to 2024-12-31: profit +1101.2%, trades 30, drawdown -40.6%, return/risk 1.90. 2020:+113% 2021:+151% 2022:-8% 2023:+57% 2024:+54% | 2022 to 2024 only: +124.1%, drawdown -30.5%, return/risk 1.01
- [tuning grid] BTC 50%/ETH 50%, 200 days, stop none, buffer 0%. 2020-08-25 to 2024-12-31: profit +934.4%, trades 54, drawdown -49.3%, return/risk 1.44. 2020:+113% 2021:+90% 2022:-9% 2023:+70% 2024:+64% | 2022 to 2024 only: +154.2%, drawdown -26.0%, return/risk 1.40
- [tuning grid] BTC 50%/ETH 50%, 200 days, stop none, buffer 3%. 2020-08-25 to 2024-12-31: profit +930.0%, trades 28, drawdown -46.0%, return/risk 1.54. 2020:+113% 2021:+129% 2022:-7% 2023:+59% 2024:+42% | 2022 to 2024 only: +110.7%, drawdown -34.0%, return/risk 0.83
- [tuning grid] BTC 50%/ETH 50%, 200 days, stop 15%, buffer 0%. 2020-08-25 to 2024-12-31: profit +934.4%, trades 54, drawdown -49.3%, return/risk 1.44. 2020:+113% 2021:+90% 2022:-9% 2023:+70% 2024:+64% | 2022 to 2024 only: +154.2%, drawdown -26.0%, return/risk 1.40
- [tuning grid] BTC 50%/ETH 50%, 200 days, stop 15%, buffer 3%. 2020-08-25 to 2024-12-31: profit +930.0%, trades 28, drawdown -46.0%, return/risk 1.54. 2020:+113% 2021:+129% 2022:-7% 2023:+59% 2024:+42% | 2022 to 2024 only: +110.7%, drawdown -34.0%, return/risk 0.83
- [tuning grid] BTC 50%/ETH 50%, 200 days, stop 25%, buffer 0%. 2020-08-25 to 2024-12-31: profit +934.4%, trades 54, drawdown -49.3%, return/risk 1.44. 2020:+113% 2021:+90% 2022:-9% 2023:+70% 2024:+64% | 2022 to 2024 only: +154.2%, drawdown -26.0%, return/risk 1.40
- [tuning grid] BTC 50%/ETH 50%, 200 days, stop 25%, buffer 3%. 2020-08-25 to 2024-12-31: profit +930.0%, trades 28, drawdown -46.0%, return/risk 1.54. 2020:+113% 2021:+129% 2022:-7% 2023:+59% 2024:+42% | 2022 to 2024 only: +110.7%, drawdown -34.0%, return/risk 0.83
- [tuning grid] BTC 50%/ETH 50%, 250 days, stop none, buffer 0%. 2020-08-25 to 2024-12-31: profit +788.7%, trades 66, drawdown -51.7%, return/risk 1.26. 2020:+113% 2021:+115% 2022:-13% 2023:+47% 2024:+51% | 2022 to 2024 only: +93.2%, drawdown -31.7%, return/risk 0.77
- [tuning grid] BTC 50%/ETH 50%, 250 days, stop none, buffer 3%. 2020-08-25 to 2024-12-31: profit +842.7%, trades 28, drawdown -50.9%, return/risk 1.32. 2020:+113% 2021:+123% 2022:-10% 2023:+49% 2024:+48% | 2022 to 2024 only: +97.4%, drawdown -31.1%, return/risk 0.82
- [tuning grid] BTC 50%/ETH 50%, 250 days, stop 15%, buffer 0%. 2020-08-25 to 2024-12-31: profit +185.3%, trades 66, drawdown -46.0%, return/risk 0.59. 2020:+44% 2021:-4% 2022:-7% 2023:+47% 2024:+51% | 2022 to 2024 only: +107.8%, drawdown -31.7%, return/risk 0.87
- [tuning grid] BTC 50%/ETH 50%, 250 days, stop 15%, buffer 3%. 2020-08-25 to 2024-12-31: profit +203.8%, trades 28, drawdown -42.9%, return/risk 0.68. 2020:+44% 2021:-1% 2022:-3% 2023:+49% 2024:+48% | 2022 to 2024 only: +112.5%, drawdown -31.1%, return/risk 0.92
- [tuning grid] BTC 50%/ETH 50%, 250 days, stop 25%, buffer 0%. 2020-08-25 to 2024-12-31: profit +788.7%, trades 66, drawdown -51.7%, return/risk 1.26. 2020:+113% 2021:+115% 2022:-13% 2023:+47% 2024:+51% | 2022 to 2024 only: +93.2%, drawdown -31.7%, return/risk 0.77
- [tuning grid] BTC 50%/ETH 50%, 250 days, stop 25%, buffer 3%. 2020-08-25 to 2024-12-31: profit +842.7%, trades 28, drawdown -50.9%, return/risk 1.32. 2020:+113% 2021:+123% 2022:-10% 2023:+49% 2024:+48% | 2022 to 2024 only: +97.4%, drawdown -31.1%, return/risk 0.82
- [tuning grid] BTC 75%/ETH 25%, 100 days, stop none, buffer 0%. 2020-08-25 to 2024-12-31: profit +600.8%, trades 136, drawdown -46.8%, return/risk 1.20. 2020:+101% 2021:+98% 2022:-29% 2023:+69% 2024:+47% | 2022 to 2024 only: +76.1%, drawdown -39.5%, return/risk 0.53
- [tuning grid] BTC 75%/ETH 25%, 100 days, stop none, buffer 3%. 2020-08-25 to 2024-12-31: profit +1048.4%, trades 46, drawdown -44.0%, return/risk 1.71. 2020:+130% 2021:+114% 2022:-23% 2023:+66% 2024:+82% | 2022 to 2024 only: +133.2%, drawdown -28.9%, return/risk 1.13
- [tuning grid] BTC 75%/ETH 25%, 100 days, stop 15%, buffer 0%. 2020-08-25 to 2024-12-31: profit +600.8%, trades 136, drawdown -46.8%, return/risk 1.20. 2020:+101% 2021:+98% 2022:-29% 2023:+69% 2024:+47% | 2022 to 2024 only: +76.1%, drawdown -39.5%, return/risk 0.53
- [tuning grid] BTC 75%/ETH 25%, 100 days, stop 15%, buffer 3%. 2020-08-25 to 2024-12-31: profit +1048.4%, trades 46, drawdown -44.0%, return/risk 1.71. 2020:+130% 2021:+114% 2022:-23% 2023:+66% 2024:+82% | 2022 to 2024 only: +133.2%, drawdown -28.9%, return/risk 1.13
- [tuning grid] BTC 75%/ETH 25%, 100 days, stop 25%, buffer 0%. 2020-08-25 to 2024-12-31: profit +600.8%, trades 136, drawdown -46.8%, return/risk 1.20. 2020:+101% 2021:+98% 2022:-29% 2023:+69% 2024:+47% | 2022 to 2024 only: +76.1%, drawdown -39.5%, return/risk 0.53
- [tuning grid] BTC 75%/ETH 25%, 100 days, stop 25%, buffer 3%. 2020-08-25 to 2024-12-31: profit +1048.4%, trades 46, drawdown -44.0%, return/risk 1.71. 2020:+130% 2021:+114% 2022:-23% 2023:+66% 2024:+82% | 2022 to 2024 only: +133.2%, drawdown -28.9%, return/risk 1.13
- [tuning grid] BTC 75%/ETH 25%, 150 days, stop none, buffer 0%. 2020-08-25 to 2024-12-31: profit +1025.2%, trades 70, drawdown -45.0%, return/risk 1.65. 2020:+130% 2021:+67% 2022:-11% 2023:+82% 2024:+81% | 2022 to 2024 only: +193.6%, drawdown -26.0%, return/risk 1.66
- [tuning grid] BTC 75%/ETH 25%, 150 days, stop none, buffer 3%. 2020-08-25 to 2024-12-31: profit +1093.8%, trades 30, drawdown -39.0%, return/risk 1.97. 2020:+130% 2021:+93% 2022:-4% 2023:+73% 2024:+62% | 2022 to 2024 only: +169.6%, drawdown -30.4%, return/risk 1.29
- [tuning grid] BTC 75%/ETH 25%, 150 days, stop 15%, buffer 0%. 2020-08-25 to 2024-12-31: profit +1025.2%, trades 70, drawdown -45.0%, return/risk 1.65. 2020:+130% 2021:+67% 2022:-11% 2023:+82% 2024:+81% | 2022 to 2024 only: +193.6%, drawdown -26.0%, return/risk 1.66
- [tuning grid] BTC 75%/ETH 25%, 150 days, stop 15%, buffer 3%. 2020-08-25 to 2024-12-31: profit +1093.8%, trades 30, drawdown -39.0%, return/risk 1.97. 2020:+130% 2021:+93% 2022:-4% 2023:+73% 2024:+62% | 2022 to 2024 only: +169.6%, drawdown -30.4%, return/risk 1.29
- [tuning grid] BTC 75%/ETH 25%, 150 days, stop 25%, buffer 0%. 2020-08-25 to 2024-12-31: profit +1025.2%, trades 70, drawdown -45.0%, return/risk 1.65. 2020:+130% 2021:+67% 2022:-11% 2023:+82% 2024:+81% | 2022 to 2024 only: +193.6%, drawdown -26.0%, return/risk 1.66
- [tuning grid] BTC 75%/ETH 25%, 150 days, stop 25%, buffer 3%. 2020-08-25 to 2024-12-31: profit +1093.8%, trades 30, drawdown -39.0%, return/risk 1.97. 2020:+130% 2021:+93% 2022:-4% 2023:+73% 2024:+62% | 2022 to 2024 only: +169.6%, drawdown -30.4%, return/risk 1.29
- [tuning grid] BTC 75%/ETH 25%, 200 days, stop none, buffer 0%. 2020-08-25 to 2024-12-31: profit +727.2%, trades 54, drawdown -56.0%, return/risk 1.11. 2020:+130% 2021:+22% 2022:-4% 2023:+81% 2024:+71% | 2022 to 2024 only: +196.0%, drawdown -26.6%, return/risk 1.64
- [tuning grid] BTC 75%/ETH 25%, 200 days, stop none, buffer 3%. 2020-08-25 to 2024-12-31: profit +797.5%, trades 28, drawdown -42.7%, return/risk 1.53. 2020:+130% 2021:+63% 2022:-4% 2023:+67% 2024:+49% | 2022 to 2024 only: +140.3%, drawdown -35.3%, return/risk 0.96
- [tuning grid] BTC 75%/ETH 25%, 200 days, stop 15%, buffer 0%. 2020-08-25 to 2024-12-31: profit +727.2%, trades 54, drawdown -56.0%, return/risk 1.11. 2020:+130% 2021:+22% 2022:-4% 2023:+81% 2024:+71% | 2022 to 2024 only: +196.0%, drawdown -26.6%, return/risk 1.64
- [tuning grid] BTC 75%/ETH 25%, 200 days, stop 15%, buffer 3%. 2020-08-25 to 2024-12-31: profit +797.5%, trades 28, drawdown -42.7%, return/risk 1.53. 2020:+130% 2021:+63% 2022:-4% 2023:+67% 2024:+49% | 2022 to 2024 only: +140.3%, drawdown -35.3%, return/risk 0.96
- [tuning grid] BTC 75%/ETH 25%, 200 days, stop 25%, buffer 0%. 2020-08-25 to 2024-12-31: profit +727.2%, trades 54, drawdown -56.0%, return/risk 1.11. 2020:+130% 2021:+22% 2022:-4% 2023:+81% 2024:+71% | 2022 to 2024 only: +196.0%, drawdown -26.6%, return/risk 1.64
- [tuning grid] BTC 75%/ETH 25%, 200 days, stop 25%, buffer 3%. 2020-08-25 to 2024-12-31: profit +797.5%, trades 28, drawdown -42.7%, return/risk 1.53. 2020:+130% 2021:+63% 2022:-4% 2023:+67% 2024:+49% | 2022 to 2024 only: +140.3%, drawdown -35.3%, return/risk 0.96
- [tuning grid] BTC 75%/ETH 25%, 250 days, stop none, buffer 0%. 2020-08-25 to 2024-12-31: profit +572.8%, trades 66, drawdown -57.3%, return/risk 0.96. 2020:+130% 2021:+34% 2022:-8% 2023:+53% 2024:+56% | 2022 to 2024 only: +118.8%, drawdown -34.9%, return/risk 0.85
- [tuning grid] BTC 75%/ETH 25%, 250 days, stop none, buffer 3%. 2020-08-25 to 2024-12-31: profit +620.6%, trades 28, drawdown -56.0%, return/risk 1.02. 2020:+130% 2021:+41% 2022:-8% 2023:+58% 2024:+53% | 2022 to 2024 only: +121.2%, drawdown -33.1%, return/risk 0.91
- [tuning grid] BTC 75%/ETH 25%, 250 days, stop 15%, buffer 0%. 2020-08-25 to 2024-12-31: profit +280.4%, trades 66, drawdown -57.7%, return/risk 0.62. 2020:+88% 2021:-11% 2022:-5% 2023:+53% 2024:+56% | 2022 to 2024 only: +126.8%, drawdown -34.9%, return/risk 0.90
- [tuning grid] BTC 75%/ETH 25%, 250 days, stop 15%, buffer 3%. 2020-08-25 to 2024-12-31: profit +308.6%, trades 28, drawdown -56.4%, return/risk 0.68. 2020:+88% 2021:-6% 2022:-5% 2023:+58% 2024:+53% | 2022 to 2024 only: +129.5%, drawdown -33.1%, return/risk 0.96
- [tuning grid] BTC 75%/ETH 25%, 250 days, stop 25%, buffer 0%. 2020-08-25 to 2024-12-31: profit +572.8%, trades 66, drawdown -57.3%, return/risk 0.96. 2020:+130% 2021:+34% 2022:-8% 2023:+53% 2024:+56% | 2022 to 2024 only: +118.8%, drawdown -34.9%, return/risk 0.85
- [tuning grid] BTC 75%/ETH 25%, 250 days, stop 25%, buffer 3%. 2020-08-25 to 2024-12-31: profit +620.6%, trades 28, drawdown -56.0%, return/risk 1.02. 2020:+130% 2021:+41% 2022:-8% 2023:+58% 2024:+53% | 2022 to 2024 only: +121.2%, drawdown -33.1%, return/risk 0.91
- [tuning result] plain rule, 2022 to 2024: profit +154.2%, trades 30, drawdown -26.0%, return/risk 1.40. 2022:-9% 2023:+70% 2024:+64%
- [tuning pick] MAIN, picked by past return/risk, for 2022: BTC 75%/ETH 25%, 100 days, stop none, buffer 3%. Rank in 2022: 35 of 72. Past rank vs next-year rank correlation +0.31
- [tuning pick] MAIN, picked by past return/risk, for 2023: BTC 50%/ETH 50%, 150 days, stop none, buffer 3%. Rank in 2023: 29 of 72. Past rank vs next-year rank correlation +0.18
- [tuning pick] MAIN, picked by past return/risk, for 2024: BTC 75%/ETH 25%, 150 days, stop none, buffer 3%. Rank in 2024: 23 of 72. Past rank vs next-year rank correlation +0.24
- [tuning result] MAIN, picked by past return/risk, 2022 to 2024: profit +96.1%, trades 30, drawdown -30.4%, return/risk 0.83. 2022:-23% 2023:+57% 2024:+62% | 42 of 72 fixed settings did better
- [tuning verdict] tuning DID NOT HELP
- [tuning pick] information, picked by past return, for 2022: BTC 25%/ETH 75%, 250 days, stop none, buffer 3%. Rank in 2022: 40 of 72. Past rank vs next-year rank correlation -0.40
- [tuning pick] information, picked by past return, for 2023: BTC 25%/ETH 75%, 250 days, stop none, buffer 3%. Rank in 2023: 71 of 72. Past rank vs next-year rank correlation -0.19
- [tuning pick] information, picked by past return, for 2024: BTC 25%/ETH 75%, 250 days, stop none, buffer 3%. Rank in 2024: 59 of 72. Past rank vs next-year rank correlation +0.10
- [tuning result] information, picked by past return, 2022 to 2024: profit +73.3%, trades 18, drawdown -29.7%, return/risk 0.68. 2022:-12% 2023:+40% 2024:+41% | 56 of 72 fixed settings did better
- [tuning spread] 72 fixed settings, 2022 to 2024, total: worst 9.42, middle 113.91, best 195.98, plain rule 154.22, plain rank 13 of 72
- [tuning spread] 72 fixed settings, 2022 to 2024, rr: worst 0.06, middle 0.86, best 1.66, plain rule 1.40, plain rank 10 of 72
- [tuning check] Stop loss code tested on made-up prices and works. On real data it changed only one case: ETH, 250 days, 15% stop, sold 2020-09-05 and then out of the market for 489 days. So the 72 combinations are really 30 different ones, and ranks "of 72" contain ties. Without the stop copies there are 24, and for 2022 to 2024 the plain rule is 5th of 24 on profit and 4th of 24 on return/risk.
- [stop] One-time tuning test finished. No more tuning.
- [exam period look, explanation only] Trade by trade breakdown of the plain 200-day rule, 2025-01-01 to 2026-12-21, because the user asked why it lost money. Results already known. No strategy or setting tested or changed.
- [explanation only] plain rule, everything, 2020-07-05 to 2026-12-21: profit +1271%, per year +49.9%, trades 88, drawdown -49%. 2020:+227% 2021:+90% 2022:-9% 2023:+70% 2024:+64% 2025:-12% 2026:-2%
- [explanation only] plain rule, ETH +692% trade replaced by cash, 2020-07-05 to 2026-12-21: profit +378%, per year +27.4%, trades 86, drawdown -37%. 2020:+82% 2021:+19% 2022:-9% 2023:+70% 2024:+64% 2025:-12% 2026:-2%
- [explanation only] plain rule, first ETH and first BTC trade replaced by cash, 2020-07-05 to 2026-12-21: profit +125%, per year +13.3%, trades 84, drawdown -37%. 2020:+0% 2021:+2% 2022:-9% 2023:+70% 2024:+64% 2025:-12% 2026:-2%
- [explanation only] plain rule, started after the big trade, 2021-06-26 to 2026-12-21: profit +135%, per year +16.9%, trades 82, drawdown -37%. 2021:+7% 2022:-9% 2023:+70% 2024:+64% 2025:-12% 2026:-2%
- [explanation only] buy and hold, everything, 2020-07-05 to 2026-12-21: profit +575%, per year +34.4%, trades 2, drawdown -76%. 2020:+225% 2021:+199% 2022:-65% 2023:+123% 2024:+84% 2025:-6% 2026:-48%
- [explanation only] buy and hold, started after the big trade, 2021-06-26 to 2026-12-21: profit +21%, per year +3.5%, trades 2, drawdown -76%. 2021:+74% 2022:-65% 2023:+123% 2024:+84% 2025:-6% 2026:-48%
- [exception] User asked in chat to see the old long/short 200-day test started after the big early trades. Goes against the CLAUDE.md rule on shorts. Same settings as gate2.py, no futures data, no real funding fees, no liquidation.
- [long/short look] long and short, check against gate2.py, 2020-07-05 to 2026-12-21: profit +832%, per year +41.2%, trades 88, drawdown -74%. 2020:+227% 2021:+13% 2022:+40% 2023:+27% 2024:+35% 2025:-28% 2026:+45%
- [long/short look] long only, 2021-06-26 to 2026-12-21: profit +135%, per year +16.9%, trades 82, drawdown -37%. 2021:+7% 2022:-9% 2023:+70% 2024:+64% 2025:-12% 2026:-2%
- [long/short look] long and short, 2021-06-26 to 2026-12-21: profit +57%, per year +8.6%, trades 84, drawdown -52%. 2021:-38% 2022:+40% 2023:+27% 2024:+35% 2025:-28% 2026:+45%
- [long/short look] long and short, assumed 10% yearly cost on shorts, 2021-06-26 to 2026-12-21: profit +20%, per year +3.3%, trades 84, drawdown -54%. 2021:-38% 2022:+27% 2023:+24% 2024:+32% 2025:-30% 2026:+34%
- [long/short look] shorts only, 2021-06-26 to 2026-12-21: profit -37%, per year -8.0%, trades 84, drawdown -68%. 2021:-43% 2022:+53% 2023:-25% 2024:-18% 2025:-20% 2026:+47%

## One-time falling-average short test, plan written BEFORE running (2026-12-21)
- HINDSIGHT-TAINTED: designed after seeing every crash in the data. Even a pass means "interesting", not "works". User approved in chat. Exception to the CLAUDE.md rule on shorts.
- Rule for each of BTC and ETH, 50/50: long when the close is above its 200-day average. Short when the close is below it AND the average is lower than 20 days ago. Otherwise cash. 20 days is the same window as idea 3, not tuned.
- Pass only if ALL hold: (a) 2021-06-26 to 2026-12-21 total above +135% AND worst drawdown shallower than -37% (long only figures); (b) 2020-07-05 to 2024-12-31 total not lower than long only.
- Information only: the same with an assumed 10% yearly cost on shorts. One run, no changes afterwards.
- [crash short test] long only, 2021-06-26 to 2026-12-21: profit +135%, per year +16.9%, trades 82, drawdown -37%, days short 0%. 2021:+7% 2022:-9% 2023:+70% 2024:+64% 2025:-12% 2026:-2%
- [crash short test] falling-average short, 2021-06-26 to 2026-12-21: profit +147%, per year +17.9%, trades 95, drawdown -46%, days short 43%. 2021:-2% 2022:+38% 2023:+33% 2024:+37% 2025:-15% 2026:+19%
- [crash short test] falling-average short, assumed 10% yearly cost on shorts, 2021-06-26 to 2026-12-21: profit +103%, per year +13.8%, trades 95, drawdown -47%, days short 43%. 2021:-3% 2022:+27% 2023:+32% 2024:+36% 2025:-17% 2026:+11%
- [crash short test] long only, 2020-07-05 to 2024-12-31: profit +1483%, per year +84.9%, trades 54, drawdown -49%, days short 0%. 2020:+227% 2021:+90% 2022:-9% 2023:+70% 2024:+64%
- [crash short test] falling-average short, 2020-07-05 to 2024-12-31: profit +1324%, per year +80.5%, trades 62, drawdown -61%, days short 25%. 2020:+227% 2021:+74% 2022:+38% 2023:+33% 2024:+37%
- [crash short verdict] (a) no, (b) no: FAIL
- [stop] Falling-average short test finished. No more short tests.
- [dry-run setup check] Gate200 (plain long-only 200-day rule) with user_data/config_dryrun.json, fee 0.36%, 2020-08-25 to 2024-12-31: profit +980.0%, round-trip trades 28, wallet drawdown -51.9%. Same as the earlier freqtrade benchmark check. No new idea.
- [forward test setup] forward.py created: paper replay of the plain long-only 200-day rule from 2026-12-21 on new public Kraken daily candles. Not a backtest of a new idea.

## One-time Fear and Greed test, plan written BEFORE running (2026-12-21)
- User approved in chat. Data: alternative.me Crypto Fear and Greed Index, saved in user_data/external/fng/fng.json. It has seen 2020 to 2026, so even a pass is weak evidence.
- Rule for each of BTC and ETH, 50/50: BUY when the close is above its 200-day average AND the PREVIOUS day's index is 80 or lower. SELL when the close is below its 200-day average. While holding, greed does not force a sale. Missing index days are filled with the last known value.
- Main setting 80. Neighbours 75 and 85, stability check only.
- Pass only if ALL hold: (a) beats long only on BOTH total and worst drawdown from 2020-07-05 to 2024-12-31; (b) the same from 2021-06-26 to 2026-12-21; (c) neighbours 75 and 85 are profitable in both windows. One run, no changes afterwards.
- [fear and greed test] long only, 2020-07-05 to 2024-12-31: profit +1483%, trades 54, drawdown -49%, average invested 64%. 2020:+227% 2021:+90% 2022:-9% 2023:+70% 2024:+64%
- [fear and greed test] skip buys when index above 80 (main), 2020-07-05 to 2024-12-31: profit +1483%, trades 54, drawdown -49%, average invested 64%. 2020:+227% 2021:+90% 2022:-9% 2023:+70% 2024:+64%
- [fear and greed test] skip buys when index above 75 (neighbour), 2020-07-05 to 2024-12-31: profit +1440%, trades 54, drawdown -49%, average invested 64%. 2020:+227% 2021:+90% 2022:-9% 2023:+70% 2024:+60%
- [fear and greed test] skip buys when index above 85 (neighbour), 2020-07-05 to 2024-12-31: profit +1483%, trades 54, drawdown -49%, average invested 64%. 2020:+227% 2021:+90% 2022:-9% 2023:+70% 2024:+64%
- [fear and greed test] long only, 2021-06-26 to 2026-12-21: profit +135%, trades 82, drawdown -37%, average invested 51%. 2021:+7% 2022:-9% 2023:+70% 2024:+64% 2025:-12% 2026:-2%
- [fear and greed test] skip buys when index above 80 (main), 2021-06-26 to 2026-12-21: profit +135%, trades 82, drawdown -37%, average invested 51%. 2021:+7% 2022:-9% 2023:+70% 2024:+64% 2025:-12% 2026:-2%
- [fear and greed test] skip buys when index above 75 (neighbour), 2021-06-26 to 2026-12-21: profit +129%, trades 82, drawdown -37%, average invested 51%. 2021:+7% 2022:-9% 2023:+70% 2024:+60% 2025:-12% 2026:-2%
- [fear and greed test] skip buys when index above 85 (neighbour), 2021-06-26 to 2026-12-21: profit +135%, trades 82, drawdown -37%, average invested 51%. 2021:+7% 2022:-9% 2023:+70% 2024:+64% 2025:-12% 2026:-2%
- [fear and greed verdict] (a) no, (b) no, (c) yes: FAIL
- [fear and greed test] long only, 2020-07-05 to 2024-12-31: profit +1483%, trades 54, drawdown -49%, average invested 64%. 2020:+227% 2021:+90% 2022:-9% 2023:+70% 2024:+64%
- [fear and greed test] skip buys when index above 80 (main), 2020-07-05 to 2024-12-31: profit +1483%, trades 54, drawdown -49%, average invested 64%. 2020:+227% 2021:+90% 2022:-9% 2023:+70% 2024:+64%
- [fear and greed test] skip buys when index above 75 (neighbour), 2020-07-05 to 2024-12-31: profit +1440%, trades 54, drawdown -49%, average invested 64%. 2020:+227% 2021:+90% 2022:-9% 2023:+70% 2024:+60%
- [fear and greed test] skip buys when index above 85 (neighbour), 2020-07-05 to 2024-12-31: profit +1483%, trades 54, drawdown -49%, average invested 64%. 2020:+227% 2021:+90% 2022:-9% 2023:+70% 2024:+64%
- [fear and greed test] long only, 2021-06-26 to 2026-12-21: profit +135%, trades 82, drawdown -37%, average invested 51%. 2021:+7% 2022:-9% 2023:+70% 2024:+64% 2025:-12% 2026:-2%
- [fear and greed test] skip buys when index above 80 (main), 2021-06-26 to 2026-12-21: profit +135%, trades 82, drawdown -37%, average invested 51%. 2021:+7% 2022:-9% 2023:+70% 2024:+64% 2025:-12% 2026:-2%
- [fear and greed test] skip buys when index above 75 (neighbour), 2021-06-26 to 2026-12-21: profit +129%, trades 82, drawdown -37%, average invested 51%. 2021:+7% 2022:-9% 2023:+70% 2024:+60% 2025:-12% 2026:-2%
- [fear and greed test] skip buys when index above 85 (neighbour), 2021-06-26 to 2026-12-21: profit +135%, trades 82, drawdown -37%, average invested 51%. 2021:+7% 2022:-9% 2023:+70% 2024:+64% 2025:-12% 2026:-2%
- [fear and greed verdict] (a) no, (b) no, (c) yes: FAIL
- [note] The 9 [fear and greed test] lines and the verdict just above were written a second time by accident (the script re-ran when imported for a check). Same numbers, not a new test. Left in place because lines are never deleted. Script now guarded.

## One-time half-now-half-later test, plan written BEFORE running (2026-12-21)
- User approved in chat. Has seen 2020 to 2026, so even a pass is weak evidence.
- Rule for each of BTC and ETH (each coin gets half the money): when the close goes above its 200-day average, buy HALF of that coin's share at that close. If the close later reaches 10% above that first buy price (and is still above the average), buy the other half. When the close falls below the average, sell everything. Next buy starts over with half.
- Main setting 10%. Neighbours 5% and 15%, stability check only.
- Pass only if ALL hold: (a) beats long only on BOTH total and worst drawdown from 2020-07-05 to 2024-12-31; (b) the same from 2021-06-26 to 2026-12-21; (c) neighbours 5% and 15% are profitable in both windows. One run, no changes afterwards.
- [half now half later test] long only, 2020-07-05 to 2024-12-31: profit +1483%, buys and sells 54, drawdown -49%, average invested 64%. 2020:+227% 2021:+90% 2022:-9% 2023:+70% 2024:+64%
- [half now half later test] add at +10% (main), 2020-07-05 to 2024-12-31: profit +1081%, buys and sells 68, drawdown -52%, average invested 62%. 2020:+201% 2021:+89% 2022:-8% 2023:+49% 2024:+51%
- [half now half later test] add at +5% (neighbour), 2020-07-05 to 2024-12-31: profit +1393%, buys and sells 68, drawdown -48%, average invested 62%. 2020:+218% 2021:+102% 2022:-8% 2023:+61% 2024:+56%
- [half now half later test] add at +15% (neighbour), 2020-07-05 to 2024-12-31: profit +1085%, buys and sells 66, drawdown -52%, average invested 61%. 2020:+201% 2021:+92% 2022:-8% 2023:+47% 2024:+52%
- [half now half later test] long only, 2021-06-26 to 2026-12-21: profit +135%, buys and sells 82, drawdown -37%, average invested 51%. 2021:+7% 2022:-9% 2023:+70% 2024:+64% 2025:-12% 2026:-2%
- [half now half later test] add at +10% (main), 2021-06-26 to 2026-12-21: profit +81%, buys and sells 98, drawdown -38%, average invested 48%. 2021:+3% 2022:-8% 2023:+49% 2024:+51% 2025:-9% 2026:-7%
- [half now half later test] add at +5% (neighbour), 2021-06-26 to 2026-12-21: profit +123%, buys and sells 98, drawdown -36%, average invested 49%. 2021:+11% 2022:-8% 2023:+61% 2024:+56% 2025:-8% 2026:-6%
- [half now half later test] add at +15% (neighbour), 2021-06-26 to 2026-12-21: profit +76%, buys and sells 96, drawdown -39%, average invested 47%. 2021:+5% 2022:-8% 2023:+47% 2024:+52% 2025:-11% 2026:-9%
- [half now half later verdict] (a) no, (b) no, (c) yes: FAIL

## One-time 75-now-25-later test, plan written BEFORE running (2026-12-21)
- User asked in chat, right after seeing the half-now-half-later result. Has seen 2020 to 2026, so even a pass is weak evidence.
- Same as half now, half later, but the first buy is 75% of that coin's share and the second buy (after a 10% rise above the first buy price, still above the average) is the last 25%. Sell everything below the average.
- Main setting 10%. Neighbours 5% and 15%, stability check only.
- Pass only if ALL hold: (a) beats long only on BOTH total and worst drawdown from 2020-07-05 to 2024-12-31; (b) the same from 2021-06-26 to 2026-12-21; (c) neighbours profitable in both windows. One run, no changes afterwards.
- [75 now 25 later test] long only, 2020-07-05 to 2024-12-31: profit +1483%, buys and sells 54, drawdown -49%, average invested 64%. 2020:+227% 2021:+90% 2022:-9% 2023:+70% 2024:+64%
- [75 now 25 later test] add last 25% at +10% (main), 2020-07-05 to 2024-12-31: profit +1270%, buys and sells 68, drawdown -50%, average invested 63%. 2020:+213% 2021:+90% 2022:-8% 2023:+59% 2024:+57%
- [75 now 25 later test] add last 25% at +5% (neighbour), 2020-07-05 to 2024-12-31: profit +1439%, buys and sells 68, drawdown -48%, average invested 63%. 2020:+222% 2021:+96% 2022:-8% 2023:+66% 2024:+60%
- [75 now 25 later test] add last 25% at +15% (neighbour), 2020-07-05 to 2024-12-31: profit +1273%, buys and sells 66, drawdown -50%, average invested 62%. 2020:+213% 2021:+91% 2022:-8% 2023:+58% 2024:+58%
- [75 now 25 later test] long only, 2021-06-26 to 2026-12-21: profit +135%, buys and sells 82, drawdown -37%, average invested 51%. 2021:+7% 2022:-9% 2023:+70% 2024:+64% 2025:-12% 2026:-2%
- [75 now 25 later test] add last 25% at +10% (main), 2021-06-26 to 2026-12-21: profit +107%, buys and sells 98, drawdown -37%, average invested 49%. 2021:+5% 2022:-8% 2023:+59% 2024:+57% 2025:-10% 2026:-5%
- [75 now 25 later test] add last 25% at +5% (neighbour), 2021-06-26 to 2026-12-21: profit +129%, buys and sells 98, drawdown -36%, average invested 50%. 2021:+9% 2022:-8% 2023:+66% 2024:+60% 2025:-10% 2026:-4%
- [75 now 25 later test] add last 25% at +15% (neighbour), 2021-06-26 to 2026-12-21: profit +104%, buys and sells 96, drawdown -37%, average invested 49%. 2021:+6% 2022:-8% 2023:+58% 2024:+58% 2025:-11% 2026:-5%
- [75 now 25 later verdict] (a) no, (b) no, (c) yes: FAIL
- [rule vs hold, explanation only] holding period 1 years, 65 start months 2020-07 to 2025-12: rule made more in 43%, smaller worst drop in 98%. Middle result: rule +24%, hold +18%. Middle worst drop: rule -29%, hold -48%.
- [rule vs hold, explanation only] holding period 2 years, 53 start months 2020-07 to 2025-12: rule made more in 66%, smaller worst drop in 100%. Middle result: rule +65%, hold +37%. Middle worst drop: rule -30%, hold -60%.
- [rule vs hold, explanation only] holding period 3 years, 41 start months 2020-07 to 2025-12: rule made more in 76%, smaller worst drop in 100%. Middle result: rule +126%, hold +87%. Middle worst drop: rule -30%, hold -67%.
- [rule vs hold, explanation only] holding period to end (2026-12-21), 65 start months 2020-07 to 2025-12: rule made more in 100%, smaller worst drop in 100%. Middle result: rule +78%, hold -11%. Middle worst drop: rule -31%, hold -68%.
