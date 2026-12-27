"""Plain long-only 200-day rule against buy and hold (BTC and ETH 50/50), from every month start.
Explanation only. No setting is tested or changed."""
import pandas as pd
from experiment import load, benchmark, score, log, START, EXAM_END

c = load(EXAM_END)
rule, hold = benchmark(c), benchmark(c) * 0 + 0.5
rows = []
for start in pd.date_range(START, "2025-12-01", freq="MS", tz="UTC"):
    for years in (1, 2, 3):
        end = start + pd.DateOffset(years=years) - pd.Timedelta(days=1)
        if end > pd.Timestamp(EXAM_END, tz="UTC"):
            continue
        r, h = score(c, rule, start, end), score(c, hold, start, end)
        rows.append(dict(start=start.date(), years=years, rule=r["total"], hold=h["total"], rdd=r["dd"], hdd=h["dd"]))
    last = pd.Timestamp(EXAM_END, tz="UTC")
    r, h = score(c, rule, start, last), score(c, hold, start, last)
    rows.append(dict(start=start.date(), years="to end", rule=r["total"], hold=h["total"], rdd=r["dd"], hdd=h["dd"]))
df = pd.DataFrame(rows)
for y, g in df.groupby(df["years"].astype(str)):
    log(f"- [rule vs hold, explanation only] holding period {y}{' years' if y != 'to end' else ' (2026-12-21)'}, {len(g)} start months 2020-07 to 2025-12: "
        f"rule made more in {(g['rule'] > g['hold']).mean() * 100:.0f}%, smaller worst drop in {(g['rdd'] > g['hdd']).mean() * 100:.0f}%. "
        f"Middle result: rule {g['rule'].median():+.0f}%, hold {g['hold'].median():+.0f}%. Middle worst drop: rule {g['rdd'].median():.0f}%, hold {g['hdd'].median():.0f}%.")
g = df[df["years"] == 1].copy()
g["gap"] = g["rule"] - g["hold"]
print("\n1-year windows where holding won by most:")
print(g.nsmallest(4, "gap")[["start", "rule", "hold"]].round(0).to_string(index=False))
print("1-year windows where the rule won by most:")
print(g.nlargest(4, "gap")[["start", "rule", "hold"]].round(0).to_string(index=False))
