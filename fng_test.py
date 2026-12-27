"""One-time test: 200-day rule that skips new buys in extreme greed. Plan in trials_log.md."""
import json
import pandas as pd
from experiment import load, benchmark, log, latch, START, DEV_END, EXAM_END

c = load(EXAM_END)
raw = json.load(open("user_data/external/fng/fng.json"))["data"]
fng = pd.Series({pd.Timestamp(int(x["timestamp"]), unit="s", tz="UTC"): float(x["value"]) for x in raw}).sort_index()
fng = fng.reindex(c.index).ffill().shift(1)  # yesterday's value only
assert fng.loc[START:].notna().all()
px = c[["BTC", "ETH"]]
avg = px.rolling(200).mean()
LATE = "2021-06-26"


def rule(limit):
    calm = pd.DataFrame({k: fng <= limit for k in px.columns})
    return latch((px > avg) & calm, px < avg) / 2


def run(name, w, start, end):
    held = w.shift(1).fillna(0.0).loc[start:end]
    ret = c[w.columns].pct_change(fill_method=None).loc[start:end]
    delta = held.diff()
    delta.iloc[0] = held.iloc[0]
    r = (held * ret).sum(axis=1) - 0.0036 * delta.abs().sum(axis=1)
    eq = pd.concat([pd.Series([1.0]), (1 + r).cumprod()])
    total, dd = (eq.iloc[-1] - 1) * 100, (eq / eq.cummax() - 1).min() * 100
    ys = " ".join(f"{y}:{v:+.0f}%" for y, v in (((1 + r).groupby(r.index.year).prod() - 1) * 100).items())
    log(f"- [fear and greed test] {name}, {start} to {end}: profit {total:+.0f}%, trades {int((delta.abs() > 1e-9).sum().sum())}, "
        f"drawdown {dd:.0f}%, average invested {held.sum(axis=1).mean() * 100:.0f}%. {ys}")
    return total, dd


def main():
    res = {}
    for start, end in [(START, DEV_END), (LATE, EXAM_END)]:
        res[("long", start)] = run("long only", benchmark(c), start, end)
        for lim in (80, 75, 85):
            res[(lim, start)] = run(f"skip buys when index above {lim}{' (main)' if lim == 80 else ' (neighbour)'}", rule(lim), start, end)
    a, b = [res[(80, s)][0] > res[("long", s)][0] and res[(80, s)][1] > res[("long", s)][1] for s in (START, LATE)]
    cc = all(res[(lim, s)][0] > 0 for lim in (75, 85) for s in (START, LATE))
    log(f"- [fear and greed verdict] (a) {'yes' if a else 'no'}, (b) {'yes' if b else 'no'}, (c) {'yes' if cc else 'no'}: "
        + ("PASS, weak evidence only" if a and b and cc else "FAIL"))
    print("days index above 80 since 2020-07-05:", f"{(fng.loc[START:] > 80).mean() * 100:.0f}%")


if __name__ == "__main__":
    main()
