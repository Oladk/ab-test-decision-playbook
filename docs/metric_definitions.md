# Metric definitions

One definition per metric, so that every team reads the same number the same way.

| Metric | Definition | Formula | Grain | Role in this test | Notes |
|---|---|---|---|---|---|
| Players | Players assigned to a version | `COUNT(*)` | version | Denominator | Every assigned player counts, including players with 0 rounds (intent-to-treat) |
| Traffic share | Share of players in a version | players in version / all players | version | Health check | Planned at 50% |
| Day-1 retention | Share of players who played again 1 day after install | `AVG(retention_1)` | version | Guardrail | As flagged in the export |
| Day-7 retention | Share of players who played again 7 days after install | `AVG(retention_7)` | version | **Primary** | As flagged in the export |
| Game rounds | Rounds played in the first 14 days after install | `sum_gamerounds` | player | Guardrail | Very skewed. Read with the median, test with Mann-Whitney |
| Absolute difference | Treatment rate minus control rate | rate(gate_40) - rate(gate_30) | metric | Decision | Reported in percentage points (pts) |
| Relative change | Change compared with control | rate(gate_40) / rate(gate_30) - 1 | metric | Communication | Easier to explain, but always shown next to the absolute difference |
| Minimum detectable effect | Smallest true change the test could detect 80% of the time at a 5% significance level | power formula for two proportions | test | Planning | 0.73 pts for day-7 retention in this test |

## Definitions to confirm with Data Engineering

- Whether "1 day" and "7 days" mean calendar days or 24-hour windows after install.
- When a player is assigned: at install, or at first launch.
