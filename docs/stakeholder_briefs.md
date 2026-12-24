# Stakeholder briefs

One short section per team: what we found, what we recommend, what we need from you.

## Game Design / Product

- **What we found:** day-7 retention is 18.20% with the gate at level 40, against 19.02% (-0.82 pts, p = 0.0016). Only part of that can come from the gate: among players who could reach it, the drop is 0.87 pts and not proven (p = 0.11), about 0.32 pts over all installs. Those players play slightly more (median 75 rounds instead of 72) but do not come back more. The gap sits in players who come back on both day 1 and day 7 (fewer) and players who come back on neither day (more).
- **Recommendation:** keep the gate at level 30. If you want to explore the "forced break" idea (an early gate keeps players from tiring of the game too quickly), test it directly: an earlier gate (level 25) or a pause at level 30 without a paywall. This test cannot confirm it.
- **What we need from you:** the hypothesis and target effect for any next gate test, written before launch (`experiment_template.md`).

## Live Ops

- **Recommendation:** ship the gate at level 30 to all new players.
- **What to monitor for 4 weeks after:** daily day-1 and day-7 retention with an alert if day-7 retention falls below 18.5% on 45,000 installs (18.2% on 10,000). A line at 19.0% would ring almost half of the time with no real problem.

## Data Engineering

- **What we found:** clean export (no duplicates, no missing values). But the treatment group has 789 more players than planned (49.56% / 50.44%, p = 0.0086), and among players with fewer than 20 rounds, for whom both versions are identical, it holds more low-engagement players (54.5% vs 53.6%, p = 0.006). The whole surplus sits among players under 30 rounds. Its cause is unknown. Also: 87 players with no round at all are flagged as back on day 1, and one account has 49,854 rounds.
- **What we need from you:** compare assignment logs with the export by install day and app version, document the retention definition, and add install date, country, device and channel to future exports (`data_issues_log.md`).

## Monetization

- **What we found:** about 320 fewer day-7 players per 100,000 installs linked to the gate, from 70 more to 720 fewer. The export has no revenue, so the money earned at the gate is not measured.
- **What we need from you:** the revenue per player of each version, and the value of a day-7 player, to replace the hypotheses in notebook 4.

## User Acquisition

- **What we found:** the part of the drop linked to the gate is small and not proven, so no change in acquisition cost can be claimed.
- **What we need from you:** the current cost per install, to put a real number on it.

## Finance

- **What we found:** with 100,000 installs a month and a day-7 player worth 2 to 10 USD, between about 640 and 3,200 USD a month at risk. These are illustrative assumptions, stated in the notebook.

## Leadership

- **Decision:** keep the gate at level 30, the current version.
- **Risk in plain words:** the later gate does not bring more players back. The loss linked to it is likely but small (about 0.3 points) and not proven. The test does not measure revenue: review the decision if the later gate earns more.
- **Process change:** future tests use a written plan before launch, a daily split check, and do not stop early (notebook 5).
