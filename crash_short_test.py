"""One-time test: short only when the 200-day average is falling. Plan in trials_log.md.
Shorts are simulated. Real funding fees and liquidation are not included."""
import pandas as pd
from experiment import load, benchmark, log, START, DEV_END, EXAM_END

c = load(EXAM_END)
px = c[["BTC", "ETH"]]
avg = px.rolling(200).mean()
long = benchmark(c)
crash = long - ((px < avg) & (avg < avg.shift(20))).astype(float) / 2
LATE = "2021-06-26"


def run(name, w, start, end, yearly_cost=0.0):
    held = w.shift(1).fillna(0.0).loc[start:end]
    ret = c[w.columns].pct_change(fill_method=None).loc[start:end]
    delta = held.diff()
    delta.iloc[0] = held.iloc[0]
    r = (held * ret).sum(axis=1) - 0.0036 * delta.abs().sum(axis=1) + held.clip(upper=0).sum(axis=1) * yearly_cost / 365
    eq = pd.concat([pd.Series([1.0]), (1 + r).cumprod()])
    total, dd = (eq.iloc[-1] - 1) * 100, (eq / eq.cummax() - 1).min() * 100
    ys = " ".join(f"{y}:{v:+.0f}%" for y, v in (((1 + r).groupby(r.index.year).prod() - 1) * 100).items())
    log(f"- [crash short test] {name}, {start} to {end}: profit {total:+.0f}%, per year {(eq.iloc[-1] ** (365 / len(r)) - 1) * 100:+.1f}%, "
        f"trades {int((delta.abs() > 1e-9).sum().sum())}, drawdown {dd:.0f}%, days short {(held < 0).any(axis=1).mean() * 100:.0f}%. {ys}")
    return total, dd


lo_late = run("long only", long, LATE, EXAM_END)
cr_late = run("falling-average short", crash, LATE, EXAM_END)
run("falling-average short, assumed 10% yearly cost on shorts", crash, LATE, EXAM_END, .10)
lo_dev = run("long only", long, START, DEV_END)
cr_dev = run("falling-average short", crash, START, DEV_END)
a = cr_late[0] > lo_late[0] and cr_late[1] > lo_late[1]
b = cr_dev[0] >= lo_dev[0]
log(f"- [crash short verdict] (a) {'yes' if a else 'no'}, (b) {'yes' if b else 'no'}: "
    + ("PASS, but hindsight-tainted: interesting, not proof" if a and b else "FAIL"))
