# Data issues log

What we found in the export, how serious it is, and who should look at it.

| # | Issue | Size | Impact on the decision | Severity | Owner | Treatment in this analysis | Suggested fix |
|---|---|---|---|---|---|---|---|
| 1 | Split away from 50/50 | 49.56% / 50.44%, 789 extra players in treatment, chi-square p = 0.0086 | Medium. It does not change the decision, but without the extra players the drop is 0.50 to 0.55 points instead of 0.82 (0.69 at most if only half are removed) (notebook 1, section 1.4), and about 0.32 points can be linked to the gate (notebook 2, section 2.2) | Medium | Data Engineering | Result rerun without the extra players under unfavorable scenarios; size reported per scenario | Compare assignment logs with the export, by install day and app version. The export has no duplicate id; the cause is unknown |
| 2 | Groups differ before any gate | Players under 20 rounds: 53.6% in control vs 54.5% in treatment (p = 0.006) | Same as issue 1, probably the same cause. Cannot come from the gate, since both versions are identical below level 20 | Medium | Data Engineering | Used as evidence for issue 1 | Same check as issue 1 |
| 3 | Players with no round flagged as retained | 3,994 players with 0 rounds; 87 flagged as back on day 1, 29 on day 7 | Low. Same rule in both groups (41 vs 46 on day 1) | Low | Data Engineering | Kept as given | Document whether "retained" means "opened the game" or "played" |
| 4 | One player with 49,854 rounds in 14 days | 1 player | None on retention, large on average rounds | Low | Data Engineering | Kept. Engagement read with medians | Add a bot / test-account filter upstream |
| 5 | Players who never played a round | 3,994 players (4.3% and 4.5%) | None. Similar share in both groups | Info | Product | Kept (intent-to-treat) | None needed. Useful as an install-quality metric |
| 6 | No install date, country, device or channel | All rows | Prevents checking the split by day and any fair segment analysis | Medium | Data Engineering | No segment results reported | Add these fields to future experiment exports |
| 7 | Retention definition not documented | All rows | Low, same definition for both groups (see issue 3) | Low | Data Engineering | Used as given | Document the definition in the tracking plan |
