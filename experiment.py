"""Runs the ideas in trials_log.md in order and stops at the first pass.
python experiment.py            development period only (data after 2024 is dropped on load)
python experiment.py exam N     final exam for idea N, allowed once
"""
import sys
import numpy as np
import pandas as pd

COST = 0.0036
START = "2020-07-05"
DEV_END = "2024-12-31"
EXAM_START, EXAM_END = "2025-01-01", "2026-12-21"
ALL = ["BTC", "ETH", "XRP", "LTC"]


def load(end):
    out = {}
    for p in ALL:
        d = pd.read_feather(f"user_data/data/kraken/{p}_USDT-1d.feather")
        d["date"] = pd.to_datetime(d["date"], utc=True)
        out[p] = d.set_index("date")["close"].sort_index().loc[:end]
    return pd.DataFrame(out)


def latch(buy, sell):
    """1 from a buy signal until a sell signal."""
    s = pd.DataFrame(np.nan, index=buy.index, columns=buy.columns)
    s[sell] = 0.0
    s[buy] = 1.0
    return s.ffill().fillna(0.0)


def gate(c, n):
    return (c > c.rolling(n).mean()).astype(float)


def weekly(w, day):
    return w.where(pd.Series(w.index.dayofweek == day, index=w.index)).ffill().fillna(0.0)


# every idea returns the target weight per coin, decided at that day's close
def benchmark(c, n=200):
    return gate(c[["BTC", "ETH"]], n) / 2


def i1(c, n, b):
    c = c[["BTC", "ETH"]]
    m = c.rolling(n).mean()
    return latch(c > m * (1 + b), c < m * (1 - b)) / 2


def i2(c, n):
    g = gate(c[["BTC", "ETH"]], n)
    return g.mul(g["BTC"], axis=0) / 2


def i3(c, n, k):
    c = c[["BTC", "ETH"]]
    m = c.rolling(n).mean()
    return ((c > m) & (m > m.shift(k))).astype(float) / 2


def i4(c, f, s):
    c = c[["BTC", "ETH"]]
    return (c.rolling(f).mean() > c.rolling(s).mean()).astype(float) / 2


def i5(c, hi, lo):
    c = c[["BTC", "ETH"]]
    return latch(c > c.shift(1).rolling(hi).max(), c < c.shift(1).rolling(lo).min()) / 2


def i6(c, n):
    c = c[["BTC", "ETH"]]
    return (c > c.shift(n)).astype(float) / 2


def i7(c, n):
    m = c / c.shift(n) - 1
    return weekly(((m.rank(axis=1, ascending=False) <= 2) & (m > 0)).astype(float) / 2, 6)


def i8(c, n, target, k):
    c = c[["BTC", "ETH"]]
    vol = c.pct_change().rolling(k).std() * np.sqrt(365)
    size = (target / vol).clip(upper=1.0)
    size = (size * 4).round() / 4  # steps of 25% so fees stay small
    return gate(c, n) * size.fillna(0.0) / 2


def i9(c, n, day):
    return weekly(gate(c[["BTC", "ETH"]], n), day) / 2


def i10(c, n):
    return gate(c, n) / 4


IDEAS = {
    1: ("gate with 3% buffer", i1, [(200, .03), (200, .02), (200, .04), (180, .03), (220, .03)]),
    2: ("coin and BTC above average", i2, [(200,), (180,), (190,), (210,), (220,)]),
    3: ("gate and rising average", i3, [(200, 20), (200, 10), (200, 30), (180, 20), (220, 20)]),
    4: ("50/200 average cross", i4, [(50, 200), (40, 200), (60, 200), (50, 180), (50, 220)]),
    5: ("55/20 breakout", i5, [(55, 20), (45, 20), (65, 20), (55, 15), (55, 25)]),
    6: ("90-day momentum", i6, [(90,), (70,), (80,), (100,), (110,)]),
    7: ("top 2 of 4 rotation", i7, [(90,), (70,), (80,), (100,), (110,)]),
    8: ("gate with volatility sizing", i8, [(200, .6, 30), (200, .5, 30), (200, .7, 30), (200, .6, 20), (200, .6, 40)]),
    9: ("gate checked weekly", i9, [(200, 6), (200, 1), (200, 2), (200, 3), (200, 4)]),
    10: ("gate on 4 coins", i10, [(200,), (180,), (190,), (210,), (220,)]),
}


def score(c, w, start, end, scale=1.0):
    held = (w * scale).shift(1).fillna(0.0).loc[start:end]
    ret = c[w.columns].pct_change(fill_method=None).fillna(0.0).loc[start:end]
    delta = held.diff()
    delta.iloc[0] = held.iloc[0]
    r = (held * ret).sum(axis=1) - COST * delta.abs().sum(axis=1)
    eq = pd.concat([pd.Series([1.0]), (1 + r).cumprod()])
    yearly = r.groupby(r.index.year).apply(lambda x: (1 + x).prod() - 1) * 100
    total, dd = (eq.iloc[-1] - 1) * 100, (eq / eq.cummax() - 1).min() * 100
    cagr = (eq.iloc[-1] ** (365 / len(r)) - 1) * 100
    return dict(yearly=yearly, total=total, dd=dd, trades=int((delta.abs() > 1e-9).sum().sum()),
                rr=cagr / -dd if dd else 0.0, exposure=held.sum(axis=1).mean() * 100)


def line(tag, params, s, start, end):
    ys = " ".join(f"{y}:{v:+.0f}%" for y, v in s["yearly"].items())
    return (f"- [{tag}] {params} {start} to {end}: profit {s['total']:+.1f}%, trades {s['trades']}, "
            f"drawdown {s['dd']:.1f}%, return/risk {s['rr']:.2f}, average invested {s['exposure']:.0f}%. {ys}")


def log(text):
    print(text)
    with open("trials_log.md", "a") as f:
        f.write(text + "\n")


def dev():
    c = load(DEV_END)
    assert c.index.max() < pd.Timestamp("2025-01-01", tz="UTC")
    b = score(c, benchmark(c), START, DEV_END)
    log(line("benchmark", (200,), b, START, DEV_END))
    for k, (name, f, params) in IDEAS.items():
        res = [score(c, f(c, *p), START, DEV_END) for p in params]
        for j, (p, s) in enumerate(zip(params, res)):
            log(line(f"idea {k} {name}, {'main' if j == 0 else 'neighbour'}", p, s, START, DEV_END))
        m = res[0]
        checks = {"total above 0": m["total"] > 0,
                  "worst year -25% or better": m["yearly"].min() >= -25,
                  "3+ good years": (m["yearly"] > 0).sum() >= 3,
                  "beats benchmark drawdown or total": m["dd"] > b["dd"] or m["total"] > b["total"],
                  "neighbours profitable": all(s["total"] > 0 for s in res[1:])}
        failed = [n for n, ok in checks.items() if not ok]
        log(f"- [verdict] idea {k}: " + ("PASS development" if not failed else "FAIL: " + ", ".join(failed)))
        if not failed:
            return


def exam(k):
    if f"[FINAL EXAM idea {k}]" in open("trials_log.md").read():
        sys.exit("This idea already had its final exam.")
    c = load(EXAM_END)
    name, f, params = IDEAS[k]
    log(line("exam reference, benchmark", (200,), score(c, benchmark(c), EXAM_START, EXAM_END), EXAM_START, EXAM_END))
    log(line(f"FINAL EXAM idea {k}", params[0], score(c, f(c, *params[0]), EXAM_START, EXAM_END), EXAM_START, EXAM_END))


if __name__ == "__main__":
    exam(int(sys.argv[2])) if sys.argv[1:2] == ["exam"] else dev()
