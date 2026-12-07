# Stakeholder briefs

One short section per team: what we found, what we recommend, what we need from you.

## Game Design / Product

- **What we found:** day-7 retention dropped from 19.02% to 18.20% with the gate at level 40 (-0.82 pts, p = 0.0016; 0.50 to 0.69 pts if the extra treatment players are not real). Day-1 retention and rounds played did not improve. The gap sits in players who come back on both day 1 and day 7 (fewer) and players who never come back (more).
- **Recommendation:** keep the gate at level 30. If you want to explore the "forced break" idea (an early gate keeps players from tiring of the game too quickly), test it directly: an earlier gate (level 25) or a pause at level 30 without a paywall. This test cannot confirm it.
- **What we need from you:** the hypothesis and target effect for any next gate test, written before launch (`experiment_template.md`).

## Live Ops

- **Recommendation:** ship the gate at level 30 to all new players.
- **What to monitor for 4 weeks after:** daily day-1 and day-7 retention against the control rates of this test (44.8% and 19.0%).

## Data Engineering

- **What we found:** clean export (no duplicates, no missing values). But the treatment group has 789 more players than planned (49.56% / 50.44%, p = 0.0086), and among players with fewer than 20 rounds, for whom both versions are identical, it holds more low-engagement players (54.5% vs 53.6%, p = 0.006). This points to extra players in the treatment group (duplicate installs, test accounts or a logging difference). Also: 87 players with no round at all are flagged as back on day 1, and one account has 49,854 rounds.
- **What we need from you:** compare assignment logs with the export by install day and app version, look for duplicate and test accounts in the treatment group, document the retention definition, and add install date, country, device and channel to future exports (`data_issues_log.md`).

## Monetization

- **What we found:** about 500 to 820 fewer day-7 players per 100,000 installs, depending on the split scenario.
- **What we need from you:** the value of a day-7 player, to replace the hypotheses in notebook 4.

## User Acquisition

- **What we found:** with the observed drop, each day-7 player costs 4.5% more to acquire with the gate at 40, whatever the cost per install.
- **What we need from you:** the current cost per install, to put a real number on it.

## Finance

- **What we found:** with 100,000 installs a month and a day-7 player worth 2 to 10 USD, between about 1,000 and 8,200 USD a month at risk. These are illustrative assumptions, stated in the notebook.

## Leadership

- **Decision:** keep the gate at level 30, the current version.
- **Risk in plain words:** no scenario shows the later gate doing better. The size of the loss depends on a gap in the split that Data Engineering must explain: 0.82 points as observed, 0.50 to 0.69 without the extra players. Keeping the current version costs nothing and can be revisited.
- **Process change:** future tests use a written plan before launch, a daily split check, and do not stop early (notebook 5).
