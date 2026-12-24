# One-page summary: should the team move the gate?

*A two-minute read. Details are in the [README](../README.md) and the [decision memo (French)](decision_memo_fr.md).*

## The problem

A mobile game team moved one thing: the first gate, where players must wait or pay, from level 30 to level 40. New players were assigned at random to one version. Product asks: **roll out the gate at level 40, or keep it at level 30?**

**Data:** public test export, 90,189 new players.

## What was delivered

- A **decision memo** a manager can sign, with next steps per team.
- A **check of the test itself** before reading any result, and a data issues log for Data Engineering.
- An **impact estimate** in players and in money, with the assumptions stated.
- A **pre-launch checklist** and an experiment template for the next tests.
- The technical work: 6 Python notebooks that run from the raw export.

## What the data shows

| Finding | Figure |
|---|---|
| Fewer players come back on day 7 in the level-40 group | 19.02% to 18.20%, a gap of 0.82 points (p = 0.0016) |
| Only part of it can come from the gate | Among players who could reach the gate: -0.87 points, not proven (p = 0.11), or about 0.32 points over all installs |
| Those players play slightly more | Median 75 rounds instead of 72, without coming back more |
| The test has a defect | The level-40 group holds 789 more players than the other, all of them under 30 rounds; cause unknown |
| The decision survives the defect | Without those players, the drop is 0.50 to 0.55 points (0.69 at most if only half are removed); no scenario favors level 40 |
| It matters in practice | About 320 fewer day-7 players per 100,000 installs, from 70 more to 720 fewer |

![Day-1 and day-7 retention by version](../reports/figures/retention_by_group.png)

## The decision

**Keep the first gate at level 30**, the current version. The later gate does not bring more players back. The loss is likely but small, and not proven. The test does not measure revenue: review the decision if the later gate earns more.

## Limits, stated plainly

- The calculation on players who could reach the gate was chosen after a first reading of the results.
- In the worst scenario for the defect, the drop is no longer significant at the 5% level (p = 0.056).
- The test could reliably see a drop of 0.73 points or more, not smaller ones.
- The money figures rest on assumed player values; Monetization must supply the real ones.

## What this project shows about how I work

Check that the data can be trusted before reading the result, say what a defect changes and what it does not, turn a percentage into players and money, and end with a decision a manager can act on.
