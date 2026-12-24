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

k["under_20_split_p"] = stats.chisquare([c.under_20, t.under_20]).pvalue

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
k["sensitivity_drop_max_all_removed"] = max(drops[2:])   # the 789 players all removed
k["sensitivity_p_min"], k["sensitivity_p_max"] = min(pvals), max(pvals)
k["sensitivity_ci_high_max"] = max(highs)

# Players who could reach the first gate: at least 30 rounds (one round per level at best).
# This calculation was added after the first reading of the results, not planned before the test.
def seen_effect(minimum):
    seen = df[df.sum_gamerounds >= minimum]
    sc, st = seen[seen.version == "gate_30"], seen[seen.version == "gate_40"]
    x, n = [st.retention_7.sum(), sc.retention_7.sum()], [len(st), len(sc)]
    lo, hi = confint_proportions_2indep(x[0], n[0], x[1], n[1], method="wald")
    return sc, st, len(seen) / len(df), lo, hi, proportions_ztest(x, n)[1]


sc, st, share_seen, lo, hi, p_seen = seen_effect(30)
k["seen_gate_30"], k["seen_gate_40"], k["seen_share"] = len(sc), len(st), share_seen
k["seen_split_p"] = stats.chisquare([len(sc), len(st)]).pvalue
k["seen_d7_gate_30"], k["seen_d7_gate_40"] = sc.retention_7.mean(), st.retention_7.mean()
k["seen_d7_difference"] = k["seen_d7_gate_40"] - k["seen_d7_gate_30"]
k["seen_d7_ci_low"], k["seen_d7_ci_high"], k["seen_d7_p"] = lo, hi, p_seen
k["gate_effect_all_installs"] = share_seen * k["seen_d7_difference"]
k["gate_effect_ci_low"], k["gate_effect_ci_high"] = share_seen * lo, share_seen * hi
k["seen_median_rounds_30"], k["seen_median_rounds_40"] = sc.sum_gamerounds.median(), st.sum_gamerounds.median()
k["seen_rounds_p"] = stats.mannwhitneyu(st.sum_gamerounds, sc.sum_gamerounds).pvalue
for minimum in (20, 25):
    k[f"seen_{minimum}_p"] = seen_effect(minimum)[-1]

# Notebook 3: smallest drop the test could see at 80% power, and players needed for 0.5 points.
base = k["d7_gate_30"]
power = NormalIndPower()
pw = lambda d: power.power(proportion_effectsize(base, base - d), nobs1=c.players, alpha=0.05, ratio=t.players / c.players)
k["minimum_detectable_drop"] = brentq(lambda d: pw(d) - 0.80, 1e-4, 0.05)
k["power_for_half_point"] = pw(0.005)
k["players_per_group_for_half_point"] = power.solve_power(proportion_effectsize(base, base - 0.005), alpha=0.05, power=0.8)

# Same question, comparing only the players who can reach the gate (0.5 points over all installs).
share, seen_base = k["seen_share"], k["seen_d7_gate_30"]
seen_needed = power.solve_power(proportion_effectsize(seen_base, seen_base - 0.005 / share), alpha=0.05, power=0.8)
k["installs_per_group_seen_only"] = seen_needed / share

# Notebook 4: players linked to the gate per 100,000 installs (negative = more players with the later gate).
k["gate_players_lost_per_100k"] = -k["gate_effect_all_installs"] * 100_000
k["gate_players_lost_per_100k_ci_low"] = -k["gate_effect_ci_high"] * 100_000
k["gate_players_lost_per_100k_ci_high"] = -k["gate_effect_ci_low"] * 100_000

out = ROOT / "reports" / "chiffres_cles.csv"
pd.Series(k, name="value").to_csv(out, header=True, index_label="figure")
print(pd.Series(k).to_string())
