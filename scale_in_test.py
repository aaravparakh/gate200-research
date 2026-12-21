"""One-time test: buy half above the 200-day average, the other half after a 10% rise. Plan in trials_log.md."""
import numpy as np
import pandas as pd
from experiment import load, benchmark, log, START, DEV_END, EXAM_END

LATE = "2021-06-26"


def sleeve(close, add):
    """Share of that coin's money invested: 0, 0.5 or 1, decided at each close."""
    avg = close.rolling(200).mean()
    out, size, entry = [], 0.0, 0.0
    for p, m in zip(close.to_numpy(), avg.to_numpy()):
        if np.isnan(m) or p < m:
            size = 0.0
        elif size == 0.0 and p > m:
            size, entry = 0.5, p
        elif size == 0.5 and p >= entry * (1 + add):
            size = 1.0
        out.append(size)
    return pd.Series(out, index=close.index)


def rule(c, add):
    return pd.DataFrame({k: sleeve(c[k], add) / 2 for k in ("BTC", "ETH")})


def run(c, name, w, start, end):
    held = w.shift(1).fillna(0.0).loc[start:end]
    ret = c[w.columns].pct_change(fill_method=None).loc[start:end]
    delta = held.diff()
    delta.iloc[0] = held.iloc[0]
    r = (held * ret).sum(axis=1) - 0.0036 * delta.abs().sum(axis=1)
    eq = pd.concat([pd.Series([1.0]), (1 + r).cumprod()])
    total, dd = (eq.iloc[-1] - 1) * 100, (eq / eq.cummax() - 1).min() * 100
    ys = " ".join(f"{y}:{v:+.0f}%" for y, v in (((1 + r).groupby(r.index.year).prod() - 1) * 100).items())
    log(f"- [half now half later test] {name}, {start} to {end}: profit {total:+.0f}%, buys and sells {int((delta.abs() > 1e-9).sum().sum())}, "
        f"drawdown {dd:.0f}%, average invested {held.sum(axis=1).mean() * 100:.0f}%. {ys}")
    return total, dd


def main():
    if "[half now half later verdict]" in open("trials_log.md").read():
        raise SystemExit("This one-time test was already run.")
    c = load(EXAM_END)
    res = {}
    for start, end in [(START, DEV_END), (LATE, EXAM_END)]:
        res[("long", start)] = run(c, "long only", benchmark(c), start, end)
        for add in (.10, .05, .15):
            res[(add, start)] = run(c, f"add at +{add:.0%}{' (main)' if add == .10 else ' (neighbour)'}", rule(c, add), start, end)
    a, b = [res[(.10, s)][0] > res[("long", s)][0] and res[(.10, s)][1] > res[("long", s)][1] for s in (START, LATE)]
    cc = all(res[(x, s)][0] > 0 for x in (.05, .15) for s in (START, LATE))
    log(f"- [half now half later verdict] (a) {'yes' if a else 'no'}, (b) {'yes' if b else 'no'}, (c) {'yes' if cc else 'no'}: "
        + ("PASS, weak evidence only" if a and b and cc else "FAIL"))


if __name__ == "__main__":
    main()
