# Stakeholder briefs

One short section per team: what matters to you, what we found, what we recommend, what we need from you.

## Game Design / Product

- **What matters to you:** whether a later gate gives players a better experience.
- **What we found:** day-7 retention dropped from 19.02% to 18.20% with the gate at level 40 (-0.82 pts, p = 0.0016). Day-1 retention and rounds played did not improve.
- **Recommendation:** keep the gate at level 30. If you want to explore further, test an earlier gate rather than a later one.
- **What we need from you:** the hypothesis and target effect for any next gate test, written before launch (`experiment_template.md`).

## Live Ops

- **What matters to you:** which version to ship and what to watch.
- **Recommendation:** ship the gate at level 30 to all new players.
- **What to monitor for 4 weeks after:** daily day-1 and day-7 retention against the control rates of this test (44.8% and 19.0%).

## Data Engineering

- **What matters to you:** whether the experiment setup worked.
- **What we found:** clean export (no duplicates, no missing values). The split is 49.56/50.44 (p = 0.0086), below the usual alarm level but worth checking. One account with 49,854 rounds.
- **What we need from you:** assignment logs by install day and app version, a bot filter, and install date, country, device and channel in future exports (`data_issues_log.md`).

## Monetization

- **What matters to you:** revenue impact.
- **What we found:** about 820 fewer day-7 players per 100,000 installs (range 310 to 1,330).
- **What we need from you:** the value of a day-7 player, to replace the hypotheses in notebook 4.

## User Acquisition

- **What matters to you:** cost of a retained player.
- **What we found:** with the gate at 40, each day-7 player costs 4.5% more to acquire, at any cost per install.
- **What we need from you:** the current cost per install, to put a real number on it.

## Finance

- **What matters to you:** order of magnitude.
- **What we found:** with 100,000 installs a month and a day-7 player worth 2 to 10 USD, between about 1,600 and 8,200 USD a month at risk. These are illustrative assumptions, stated in the notebook.

## Leadership

- **Decision:** keep the gate at level 30.
- **Risk in plain words:** if the later gate were in fact harmless, a result this clear would appear by chance less than 2 times in 1,000.
- **Process change:** future tests use a written plan before launch and do not stop early (notebook 5).
