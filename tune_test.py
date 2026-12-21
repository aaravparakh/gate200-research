"""One-time walk-forward tuning test. The plan is in trials_log.md. Data after 2024 is never loaded."""
import itertools
import numpy as np
import pandas as pd
from experiment import load, score, benchmark, log, DEV_END

TRAIN_START = "2020-08-25"
TESTS = [2022, 2023, 2024]
GRID = list(itertools.product([.25, .5, .75], [100, 150, 200, 250], [None, .15, .25], [0.0, .03]))
PLAIN = (.5, 200, None, 0.0)


def position(close, n, stop, buf):
    """1 when invested, decided with data up to and including that day's close."""
    avg = close.rolling(n).mean()
    out, held, entry, blocked = [], False, 0.0, False
    for p, m in zip(close.to_numpy(), avg.to_numpy()):
        if not np.isnan(m):
            if p < m:
                blocked = False
            if held:
                if p < m * (1 - buf):
                    held = False
                elif stop is not None and p <= entry * (1 - stop):
                    held, blocked = False, p >= m
            elif p > m * (1 + buf) and not blocked:
                held, entry = True, p
        out.append(float(held))
    return pd.Series(out, index=close.index)


def weights(c, cfg):
    share, n, stop, buf = cfg
    return pd.DataFrame({"BTC": position(c["BTC"], n, stop, buf) * share,
                         "ETH": position(c["ETH"], n, stop, buf) * (1 - share)})


def label(cfg):
    share, n, stop, buf = cfg
    return f"BTC {share:.0%}/ETH {1 - share:.0%}, {n} days, stop {'none' if stop is None else f'{stop:.0%}'}, buffer {buf:.0%}"


def show(s):
    ys = " ".join(f"{y}:{v:+.0f}%" for y, v in s["yearly"].items())
    return f"profit {s['total']:+.1f}%, trades {s['trades']}, drawdown {s['dd']:.1f}%, return/risk {s['rr']:.2f}. {ys}"


def main():
    if "[tuning result]" in open("trials_log.md").read():
        raise SystemExit("The one-time tuning test was already run.")
    c = load(DEV_END)
    W = {g: weights(c, g) for g in GRID}
    # self checks: plain setting equals the benchmark, and hiding later data never changes earlier decisions
    assert np.allclose(W[PLAIN], benchmark(c))
    short = c.loc[:"2023-03-15"]
    assert all(np.allclose(weights(short, g), W[g].loc[:"2023-03-15"]) for g in GRID)

    unseen = {g: score(c, W[g], "2022-01-01", DEV_END) for g in GRID}
    for g in GRID:
        log(f"- [tuning grid] {label(g)}. {TRAIN_START} to {DEV_END}: {show(score(c, W[g], TRAIN_START, DEV_END))} "
            f"| 2022 to 2024 only: {unseen[g]['total']:+.1f}%, drawdown {unseen[g]['dd']:.1f}%, return/risk {unseen[g]['rr']:.2f}")

    plain = unseen[PLAIN]
    log(f"- [tuning result] plain rule, 2022 to 2024: {show(plain)}")
    use_year = (c.index + pd.Timedelta(days=1)).year  # a decision at the close is used the next day
    for goal, name in [("rr", "MAIN, picked by past return/risk"), ("total", "information, picked by past return")]:
        w = W[PLAIN].copy()
        for y in TESTS:
            end = f"{y - 1}-12-31"
            past = pd.Series({i: score(c, W[g], TRAIN_START, end)[goal] for i, g in enumerate(GRID)})
            nxt = pd.Series({i: score(c, W[g], f"{y}-01-01", f"{y}-12-31")[goal] for i, g in enumerate(GRID)})
            i = past.idxmax()
            w[use_year == y] = W[GRID[i]][use_year == y]
            log(f"- [tuning pick] {name}, for {y}: {label(GRID[i])}. Rank in {y}: {int(nxt.rank(ascending=False)[i])} of 72. "
                f"Past rank vs next-year rank correlation {past.rank().corr(nxt.rank()):+.2f}")
        s = score(c, w, "2022-01-01", DEV_END)
        better = sum(u[goal] > s[goal] for u in unseen.values())
        log(f"- [tuning result] {name}, 2022 to 2024: {show(s)} | {better} of 72 fixed settings did better")
        if goal == "rr":
            log("- [tuning verdict] " + ("tuning HELPED" if s["total"] > plain["total"] and s["rr"] > plain["rr"] else "tuning DID NOT HELP"))
    for k in ("total", "rr"):
        v = pd.Series([u[k] for u in unseen.values()])
        log(f"- [tuning spread] 72 fixed settings, 2022 to 2024, {k}: worst {v.min():.2f}, middle {v.median():.2f}, best {v.max():.2f}, plain rule {plain[k]:.2f}, "
            f"plain rank {int((v > plain[k]).sum()) + 1} of 72")


if __name__ == "__main__":
    main()
