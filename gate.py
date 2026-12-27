import sys
import numpy as np
import pandas as pd

DATA = sys.argv[1] if len(sys.argv) > 1 else "user_data/data/kraken"
COST = 0.0036  # 0.26% fee plus 0.10% slippage, charged on every buy and every sell
PAIRS = ["BTC/USDT", "ETH/USDT"]


def load(pair):
    df = pd.read_feather(f"{DATA}/{pair.replace('/', '_')}-1d.feather")
    df["date"] = pd.to_datetime(df["date"], utc=True)
    return df.set_index("date")["close"].sort_index()


def gated(close, window, start):
    sma = close.rolling(window).mean()
    ret = close.pct_change()
    sig = (close > sma).astype(float)
    sig[sma.isna()] = 0.0
    held = sig.shift(1).fillna(0.0)  # decided at yesterday's close, held today
    delta = held.diff().fillna(held)
    r = held * ret - COST * delta.abs()
    r = r.loc[start:]
    trades = int((delta.loc[start:] != 0).sum())
    return r, trades


def hold(close, start):
    r = close.pct_change().loc[start:].copy()
    r.iloc[0] -= COST
    return r, 1


def summarize(r):
    yearly = r.groupby(r.index.year).apply(lambda x: (1 + x).prod() - 1) * 100
    eq = (1 + r).cumprod()
    total = (eq.iloc[-1] - 1) * 100
    mdd = (eq / eq.cummax() - 1).min() * 100
    return yearly, total, mdd


def table(title, rows):
    print(f"\n{title}")
    years = sorted({y for _, (yr, _, _, _) in rows for y in yr.index})
    head = "".ljust(16) + "".join(str(y).rjust(9) for y in years) + "   total   maxDD  trades"
    print(head)
    for name, (yr, total, mdd, n) in rows:
        line = name.ljust(16)
        for y in years:
            line += (f"{yr[y]:+.0f}%" if y in yr.index else "-").rjust(9)
        line += f"{total:+8.0f}%{mdd:7.0f}%{n:8d}"
        print(line)


closes = {p: load(p) for p in PAIRS}
start = max(c.rolling(200).mean().first_valid_index() for c in closes.values())
print(f"Evaluated from {start.date()} (first day a 200-day average exists) to {max(c.index.max() for c in closes.values()).date()}")
print(f"Cost charged: {COST*100:.2f}% per buy and per sell. First year is partial.")

series = {}
for pair, c in closes.items():
    rows = []
    for name, (r, n) in [("buy and hold", hold(c, start)),
                         ("SMA200 gate", gated(c, 200, start)),
                         ("SMA100 gate", gated(c, 100, start))]:
        yr, total, mdd = summarize(r)
        rows.append((name, (yr, total, mdd, n)))
        series[(pair, name)] = (r, n)
    table(pair, rows)

rows = []
for name in ["buy and hold", "SMA200 gate", "SMA100 gate"]:
    parts = [series[(p, name)][0] for p in PAIRS]
    r = pd.concat(parts, axis=1).dropna().mean(axis=1)
    n = sum(series[(p, name)][1] for p in PAIRS)
    yr, total, mdd = summarize(r)
    rows.append((name, (yr, total, mdd, n)))
table("BTC + ETH 50/50", rows)
