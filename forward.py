"""Forward paper test of the plain long-only 200-day rule. Fake money only, no API keys.
Run it any time. It downloads public daily candles from Kraken and replays every day since
the start date, so days when the computer was off are filled in. Only finished candles are used.

  cd ~/freqtrade && source .venv/bin/activate && python forward.py
"""
from datetime import datetime, timezone
from pathlib import Path
import ccxt
import pandas as pd

START = "2026-12-21"   # rule frozen on this date, the first decision is at this day's close
COST = 0.0036          # 0.26% fee plus 0.10% slippage, per buy and per sell
MONEY = 1000.0         # fake USDT, half per coin, no rebalancing (like freqtrade)
PAIRS = ["BTC/USDT", "ETH/USDT"]
OUT = Path("user_data/forward")


def candles(ex, pair):
    rows = ex.fetch_ohlcv(pair, "1d", limit=720)  # public data, no account needed
    df = pd.DataFrame(rows, columns=["ts", "open", "high", "low", "close", "volume"])
    df["date"] = pd.to_datetime(df["ts"], unit="ms", utc=True)
    today = pd.Timestamp(datetime.now(timezone.utc).date(), tz="UTC")
    return df[df["date"] < today].set_index("date")["close"]  # drop today's unfinished candle


def replay(close):
    avg = close.rolling(200).mean()
    hold = (close > avg).astype(float)
    hold[avg.isna()] = 0.0
    hold = hold.loc[START:]
    ret = close.pct_change().loc[START:]
    value, held, rows = MONEY / len(PAIRS), 0.0, []
    for day in hold.index:
        if day != hold.index[0]:
            value *= 1 + held * ret[day]
        signal = hold[day]
        action = "BUY" if signal > held else "SELL" if signal < held else ""
        if action:
            value *= 1 - COST
        held = signal
        rows.append({"date": day.date(), "close": round(close[day], 2), "avg200": round(avg[day], 2),
                     "position": "HOLD" if held else "CASH", "action": action, "value": round(value, 2)})
    return pd.DataFrame(rows)


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    ex = ccxt.kraken()
    total, hold_total = 0.0, 0.0
    for pair in PAIRS:
        close = candles(ex, pair)
        close.to_csv(OUT / f"{pair.replace('/', '_')}-1d.csv")
        if close.index[-1] < pd.Timestamp(START, tz="UTC"):
            avg = close.rolling(200).mean().iloc[-1]
            side = "HOLD" if close.iloc[-1] > avg else "CASH"
            print(f"\n{pair}: waiting for the {START} candle to finish (00:00 UTC). "
                  f"Last finished day {close.index[-1].date()}: close {close.iloc[-1]:,.2f}, "
                  f"200-day avg {avg:,.2f}, so the rule would be in {side}.")
            total += MONEY / len(PAIRS)
            hold_total += MONEY / len(PAIRS)
            continue
        led = replay(close)
        led.to_csv(OUT / f"ledger_{pair.replace('/', '_')}.csv", index=False)
        bh = MONEY / len(PAIRS) * (1 - COST) * close.iloc[-1] / close.loc[START]
        total += led["value"].iloc[-1]
        hold_total += bh
        last = led.iloc[-1]
        gap = (last["close"] / last["avg200"] - 1) * 100
        print(f"\n{pair}: last finished day {last['date']}, close {last['close']:,}, 200-day avg {last['avg200']:,} ({gap:+.1f}%)")
        print(f"  Now: {last['position']}. Value {last['value']:,.2f} of {MONEY / len(PAIRS):,.0f}. Buy and hold would be {bh:,.2f}.")
        trades = led[led["action"] != ""]
        for _, t in trades.iterrows():
            print(f"  {t['date']}  {t['action']} at {t['close']:,}")
        if trades.empty:
            print("  No trades yet.")
    print(f"\nTotal: rule {total:,.2f} USDT ({(total / MONEY - 1) * 100:+.1f}%), buy and hold {hold_total:,.2f} ({(hold_total / MONEY - 1) * 100:+.1f}%) since {START}.")
    print(f"Ledgers saved in {OUT}/. Fake money, research only.")


if __name__ == "__main__":
    main()
