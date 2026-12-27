"""How much of the plain 200-day rule's result depends on its biggest trade.
Explanation only. No setting is tested or changed."""
import pandas as pd
from experiment import load, benchmark, score, log, START, EXAM_END

c = load(EXAM_END)
rule = benchmark(c)
hold = rule * 0 + 0.5
no_eth = rule.copy()
no_eth.loc[:"2021-06-24", "ETH"] = 0.0  # the ETH trade was held 2020-07-06 to 2021-06-25
no_both = no_eth.copy()
no_both.loc[:"2021-05-18", "BTC"] = 0.0  # the BTC trade was held 2020-07-06 to 2021-05-19
LATE = "2021-06-26"
for name, w, start in [("plain rule, everything", rule, START),
                       ("plain rule, ETH +692% trade replaced by cash", no_eth, START),
                       ("plain rule, first ETH and first BTC trade replaced by cash", no_both, START),
                       ("plain rule, started after the big trade", rule, LATE),
                       ("buy and hold, everything", hold, START),
                       ("buy and hold, started after the big trade", hold, LATE)]:
    s = score(c, w, start, EXAM_END)
    years = (pd.Timestamp(EXAM_END) - pd.Timestamp(start)).days / 365
    ys = " ".join(f"{y}:{v:+.0f}%" for y, v in s["yearly"].items())
    log(f"- [explanation only] {name}, {start} to {EXAM_END}: profit {s['total']:+.0f}%, per year {((1 + s['total'] / 100) ** (1 / years) - 1) * 100:+.1f}%, "
        f"trades {s['trades']}, drawdown {s['dd']:.0f}%. {ys}")
