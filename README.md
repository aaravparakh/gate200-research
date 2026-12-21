# 200-day trend rule on BTC and ETH: a backtest study

Research only, fake money only. Not financial advice.

## The rule
Hold Bitcoin and Ethereum (half the money each) while each coin's daily close is above its 200-day average. Otherwise hold cash. Long only, no borrowing, checked once a day.

## Main results (0.36% cost per buy or sell, 2020-07-05 to 2026-12-21)
| | 200-day rule | Buy and hold |
|---|---|---|
| Total | +1271% | +575% |
| Worst drop | -49% | -76% |
| From 2021-06-26 (after the big early trade) | +135% | +21% |

- One ETH trade (July 2020 to June 2021, +692%) did most of the work. From mid-2021 the rule made about +17% a year.
- Its reliable benefit is a smaller worst drop. On profit it often lags holding in booms and wins by sitting out crashes.
- Nothing tried beat it: buffer, tuning 72 combinations, stop losses, shorts, crash-only shorts, a Fear and Greed filter, buying in two steps.

Full write-up: [RESULTS.md](RESULTS.md). Every test run, including failures: [trials_log.md](trials_log.md). Rules: [PROTOCOL.md](PROTOCOL.md).

## Files
| File | What it does |
|---|---|
| gate.py, gate2.py | Original benchmark: 200-day rule vs buy and hold, and the long/short version |
| experiment.py | Shared engine and the first idea list (idea 1 passed, then the search stopped) |
| tune_test.py | One-time walk-forward tuning test (split, days, stop loss, buffer) |
| without_big_trade.py | Results with and without the biggest trade |
| shorts_after_big_trade.py, crash_short_test.py | Long/short tests |
| fng_test.py | Fear and Greed filter test |
| scale_in_test.py, scale_in_75_test.py | Buying in two steps |
| vs_hold.py | Rule vs buy and hold from every month start |
| forward.py | Forward paper test on new Kraken daily candles, can run any time |
| user_data/strategies/Gate200.py | The plain rule as a freqtrade strategy |
| user_data/strategies/GateBuffer.py | The 3% buffer version as a freqtrade strategy |
| user_data/config_dryrun.json | freqtrade dry-run config (fake money, no keys) |

## Data
- user_data/data/kraken: Kraken daily candles (USDT pairs) for BTC, ETH, XRP and LTC, downloaded with freqtrade, ending 2026-12-21.
- user_data/external/fng/fng.json: Crypto Fear and Greed Index from alternative.me (https://alternative.me/crypto/fear-and-greed-index/), credit to them.

## How to run
```
python3 -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
python gate.py
python vs_hold.py
python forward.py
```
Run scripts from this folder. Most scripts append their results to trials_log.md. The one-time tests refuse to run again because the log already holds their verdict. To re-check them, use a copy of this folder.

## Known limits
- Results depend on one boom and two crashes.
- BTC and ETH were chosen knowing they survived and grew.
- All data through 2026 has been seen many times, so these backtests cannot prove more. Only forward testing can.
- The quick method assumes free daily rebalancing between the two coins. freqtrade, which does not rebalance, showed slightly deeper drops.
