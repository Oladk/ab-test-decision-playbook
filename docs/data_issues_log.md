# Data issues log

What we found in the export, how serious it is, and who should look at it.

| # | Issue | Size | Impact on the decision | Severity | Owner | Treatment in this analysis | Suggested fix |
|---|---|---|---|---|---|---|---|
| 1 | Split slightly away from 50/50 | 49.56% / 50.44%, chi-square p = 0.0086 | Low. The gap (789 players) is too small to create the retention result | Medium | Data Engineering | Results read, issue flagged | Compare assignment logs with the export, by install day and app version |
| 2 | One player with 49,854 rounds in 14 days | 1 player | None on retention, large on average rounds | Low | Data Engineering | Kept. Engagement read with medians | Add a bot / test-account filter upstream |
| 3 | Players who never played a round | 3,994 players (4.3% and 4.5%) | None. Similar share in both groups | Info | Product | Kept (intent-to-treat) | None needed. Useful as an install-quality metric |
| 4 | No install date, country, device or channel | All rows | Prevents checking the split by day and any fair segment analysis | Medium | Data Engineering | No segment results reported | Add these fields to future experiment exports |
| 5 | Retention definition not documented | All rows | Low, same definition for both groups | Low | Data Engineering | Used as given | Document the definition in the tracking plan |
