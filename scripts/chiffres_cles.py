"""Key figures of the case, recomputed from the raw export with the same rules as notebooks 1 to 4.
Writes reports/chiffres_cles.csv, read by the French deck and memo (scripts/construire_livrables.py).

Run from the repository root, after scripts/get_data.py:
    python scripts/chiffres_cles.py
"""
from pathlib import Path

import numpy as np
import pandas as pd
from scipy import stats
from scipy.optimize import brentq
from statsmodels.stats.power import NormalIndPower
from statsmodels.stats.proportion import confint_proportions_2indep, proportion_effectsize, proportions_ztest

ROOT = Path(__file__).resolve().parents[1]
df = pd.read_csv(ROOT / "data" / "raw" / "cookie_cats.csv")
for col in ("retention_1", "retention_7"):
    df[col] = df[col].astype(str).str.lower().eq("true")

g = df.groupby("version").agg(players=("userid", "size"), d1=("retention_1", "sum"), d7=("retention_7", "sum"),
                              under_20=("sum_gamerounds", lambda s: (s < 20).sum()))
g["under_20_back_d7"] = df[df.sum_gamerounds < 20].groupby("version").retention_7.sum()
c, t = g.loc["gate_30"], g.loc["gate_40"]
k = {}
k["players"] = len(df)
k["players_gate_30"], k["players_gate_40"] = c.players, t.players
k["split_gap"] = t.players - c.players
k["share_gate_40"] = t.players / len(df)
k["median_rounds_gate_30"] = df[df.version == "gate_30"].sum_gamerounds.median()
k["median_rounds_gate_40"] = df[df.version == "gate_40"].sum_gamerounds.median()
k["split_p"] = stats.chisquare(g.players, np.full(2, len(df) / 2)).pvalue

for day in ("d1", "d7"):
    k[f"{day}_gate_30"], k[f"{day}_gate_40"] = c[day] / c.players, t[day] / t.players
    k[f"{day}_difference"] = k[f"{day}_gate_40"] - k[f"{day}_gate_30"]
    k[f"{day}_p"] = proportions_ztest([t[day], c[day]], [t.players, c.players])[1]
low, high = confint_proportions_2indep(t.d7, t.players, c.d7, c.players, method="wald")
k["d7_ci_low"], k["d7_ci_high"] = low, high

k["under_20_share_gate_30"], k["under_20_share_gate_40"] = c.under_20 / c.players, t.under_20 / t.players
k["under_20_p"] = proportions_ztest([t.under_20, c.under_20], [t.players, c.players])[1]

# Notebook 1: remove the extra players under scenarios unfavorable to the conclusion.
rate_low = t.under_20_back_d7 / t.under_20
drops, pvals, highs = [], [], []
for removed in (k["split_gap"] // 2, k["split_gap"]):
    for rate in (0.0, rate_low):
        nt, xt = t.players - removed, t.d7 - round(removed * rate)
        lo, hi = confint_proportions_2indep(xt, nt, c.d7, c.players, method="wald")
        drops.append(c.d7 / c.players - xt / nt)
        pvals.append(proportions_ztest([xt, c.d7], [nt, c.players])[1])
        highs.append(hi)
k["sensitivity_drop_min"], k["sensitivity_drop_max"] = min(drops), max(drops)
k["sensitivity_p_min"], k["sensitivity_p_max"] = min(pvals), max(pvals)
k["sensitivity_ci_high_max"] = max(highs)

# Notebook 3: smallest drop the test could see at 80% power, and players needed for 0.5 points.
base = k["d7_gate_30"]
power = NormalIndPower()
pw = lambda d: power.power(proportion_effectsize(base, base - d), nobs1=c.players, alpha=0.05, ratio=t.players / c.players)
k["minimum_detectable_drop"] = brentq(lambda d: pw(d) - 0.80, 1e-4, 0.05)
k["power_for_half_point"] = pw(0.005)
k["players_per_group_for_half_point"] = power.solve_power(proportion_effectsize(base, base - 0.005), alpha=0.05, power=0.8)

# Notebook 4: impact per 100,000 installs, between the cautious (worst scenario) and the observed drop.
k["day7_players_lost_per_100k_low"] = k["sensitivity_drop_min"] * 100_000
k["day7_players_lost_per_100k_high"] = -k["d7_difference"] * 100_000
k["day7_players_lost_per_100k_ci_high"] = -k["d7_ci_low"] * 100_000
k["cost_per_day7_player_increase"] = k["d7_gate_30"] / k["d7_gate_40"] - 1

out = ROOT / "reports" / "chiffres_cles.csv"
pd.Series(k, name="value").to_csv(out, header=True, index_label="figure")
print(pd.Series(k).to_string())
