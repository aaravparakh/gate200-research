import sys
import pandas as pd

DATA = sys.argv[1] if len(sys.argv) > 1 else "user_data/data/kraken"
COST = 0.0036  # 0.26% fee plus 0.10% slippage, charged on every buy, sell and short
PAIRS = ["BTC/USDT", "ETH/USDT"]
NAMES = {1.0: "LONG", -1.0: "SHORT", 0.0: "CASH"}


def load(pair):
    df = pd.read_feather(f"{DATA}/{pair.replace('/', '_')}-1d.feather")
    df["date"] = pd.to_datetime(df["date"], utc=True)
    return df.set_index("date")["close"].sort_index()


def signal(close, window, short):
    sma = close.rolling(window).mean()
    sig = pd.Series(0.0, index=close.index)
    sig[close > sma] = 1.0
    if short:
        sig[close < sma] = -1.0
    sig[sma.isna()] = 0.0
    return sig, sma


def simulate(close, window, short, start):
    sig, _ = signal(close, window, short)
    ret = close.pct_change()
    held = sig.shift(1).fillna(0.0)  # decided at yesterday's close, held today
    delta = held.diff().fillna(held)
    r = held * ret - COST * delta.abs()  # a flip from long to short pays for two trades
    return r.loc[start:], int((delta.loc[start:] != 0).sum())


def hold(close, start):
    r = close.pct_change().loc[start:].copy()
    r.iloc[0] -= COST
    return r, 1


def summarize(r):
    yearly = r.groupby(r.index.year).apply(lambda x: (1 + x).prod() - 1) * 100
    eq = (1 + r).cumprod()
    return yearly, (eq.iloc[-1] - 1) * 100, (eq / eq.cummax() - 1).min() * 100


def table(title, rows):
    print(f"\n{title}")
    years = sorted({y for _, (yr, _, _, _) in rows for y in yr.index})
    print("".ljust(18) + "".join(str(y).rjust(9) for y in years) + "   total   maxDD  trades")
    for name, (yr, total, mdd, n) in rows:
        line = name.ljust(18)
        for y in years:
            line += (f"{yr[y]:+.0f}%" if y in yr.index else "-").rjust(9)
        print(line + f"{total:+8.0f}%{mdd:7.0f}%{n:8d}")


closes = {p: load(p) for p in PAIRS}
start = max(c.rolling(200).mean().first_valid_index() for c in closes.values())
print(f"Evaluated from {start.date()} to {max(c.index.max() for c in closes.values()).date()}. First year is partial.")
print(f"Cost: {COST*100:.2f}% per trade. Shorts are simulated: no funding fees, no liquidation, 1x.")

VARIANTS = [("long only 200", 200, False), ("long/short 200", 200, True),
            ("long only 100", 100, False), ("long/short 100", 100, True)]
series = {}
for pair, c in closes.items():
    rows = []
    r, n = hold(c, start)
    series[(pair, "buy and hold")] = (r, n)
    for name, w, sh in VARIANTS:
        series[(pair, name)] = simulate(c, w, sh, start)
    for name in ["buy and hold"] + [v[0] for v in VARIANTS]:
        r, n = series[(pair, name)]
        yr, total, mdd = summarize(r)
        rows.append((name, (yr, total, mdd, n)))
    table(pair, rows)

rows = []
for name in ["buy and hold"] + [v[0] for v in VARIANTS]:
    r = pd.concat([series[(p, name)][0] for p in PAIRS], axis=1).dropna().mean(axis=1)
    yr, total, mdd = summarize(r)
    rows.append((name, (yr, total, mdd, sum(series[(p, name)][1] for p in PAIRS))))
table("BTC + ETH 50/50", rows)

print("\nSIGNALS (200-day long/short). Each line is a day the signal changed, closing price shown.")
for pair, c in closes.items():
    sig, sma = signal(c, 200, True)
    sig = sig.loc[start:]
    changes = sig[sig != sig.shift(1)].iloc[1:]
    print(f"\n{pair}: last 10 changes")
    for d, s in changes.tail(10).items():
        print(f"  {d.date()}  switch to {NAMES[s]:5s}  price {c[d]:,.2f}")
    last = c.index[-1]
    gap = (c.iloc[-1] / sma.iloc[-1] - 1) * 100
    print(f"  NOW ({last.date()}, latest candle may be unfinished): {NAMES[sig.iloc[-1]]}, price is {gap:+.1f}% vs its 200-day average")
