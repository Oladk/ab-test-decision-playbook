# Project charter

## Business context

Cookie Cats is a free-to-play mobile puzzle game. At some levels a gate blocks progress. The player must either wait or pay to continue. Gates slow down players who play a lot, and they are also a monetization point.

The team moved the first gate from level 30 to level 40, then assigned new players at random to one of the two versions.

## The question

**Should we move the first gate to level 40, or keep it at level 30?**

## Stakeholders

| Team | What they need from this work |
|---|---|
| Game Design / Product | A clear yes or no on the gate position, and an explanation they can act on |
| Live Ops | Which version to ship to all new players, and what to monitor after |
| Data Engineering | Confirmation that assignment and logging worked, or a precise request if not |
| Monetization | The size of the effect in players, so they can attach a value to it |
| User Acquisition | The effect on the cost of a retained player |
| Finance | An order of magnitude of the money at stake, with assumptions stated |
| Leadership | A one-page decision with the risk explained in plain words |

## Success criteria (written as a pre-launch plan would fix them)

- Primary metric: day-7 retention. The later gate is rolled out only if day-7 retention does not drop.
- Guardrails: day-1 retention and game rounds in the first 14 days should not drop.
- Significance level 5%, two-sided tests.
- The experiment must pass basic health checks (split, duplicates, missing values) before results are read.

## Scope

- In: the exported results of the test (one row per player, 90,189 players).
- Out: revenue data, player attributes (country, device, channel), anything after day 14. None of these are in the export.

## Deliverables

0. First look at the export and consistency checks (notebook 0)
1. Can the test be trusted: split, groups before any gate, sensitivity of the result (notebook 1)
2. Did retention change, and why (notebook 2)
3. How sure are we: bootstrap and power (notebook 3)
4. What it costs, and the decision (notebook 4)
5. Two common mistakes explained (notebook 5)
6. Decision memo in French for leadership (`decision_memo_fr.md`)
7. Reusable experiment template and pre-launch checklist
