"""The old long/short 200-day test (gate2.py), started after the 2020 to 2021 boom.
Shorts are simulated. Real funding fees and liquidation are not included."""
import pandas as pd
from experiment import load, benchmark, score, log, START, EXAM_END

c = load(EXAM_END)
long = benchmark(c)
avg = c[["BTC", "ETH"]].rolling(200).mean()
short = -(c[["BTC", "ETH"]] < avg).astype(float) / 2
LATE = "2021-06-26"


def run(name, w, start, yearly_cost=0.0):
    s = score(c, w, start, EXAM_END)
    held = w.shift(1).fillna(0.0).loc[start:]
    ret = c[w.columns].pct_change(fill_method=None).loc[start:]
    delta = held.diff()
    delta.iloc[0] = held.iloc[0]
    r = (held * ret).sum(axis=1) - 0.0036 * delta.abs().sum(axis=1) + held.clip(upper=0).sum(axis=1) * yearly_cost / 365
    eq = pd.concat([pd.Series([1.0]), (1 + r).cumprod()])
    if not yearly_cost:
        assert abs((eq.iloc[-1] - 1) * 100 - s["total"]) < 1e-6
    ys = " ".join(f"{y}:{v:+.0f}%" for y, v in (((1 + r).groupby(r.index.year).prod() - 1) * 100).items())
    log(f"- [long/short look] {name}, {start} to {EXAM_END}: profit {(eq.iloc[-1] - 1) * 100:+.0f}%, per year {(eq.iloc[-1] ** (365 / len(r)) - 1) * 100:+.1f}%, "
        f"trades {s['trades']}, drawdown {(eq / eq.cummax() - 1).min() * 100:.0f}%. {ys}")


run("long and short, check against gate2.py", long + short, START)
run("long only", long, LATE)
run("long and short", long + short, LATE)
run("long and short, assumed 10% yearly cost on shorts", long + short, LATE, .10)
run("shorts only", short, LATE)
