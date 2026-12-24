# Pre-launch checklist (Engineering and Data)

To be checked before the first user enters the test.

## Assignment

- [ ] The unit of randomization is the one in the plan (user, not session)
- [ ] Assignment is stable: a user always sees the same version, on every device they use
- [ ] The split is the one in the plan, and it is checked on a test account in each version
- [ ] Assignment happens at the point written in the plan (install or first launch), and that point is logged

## Logging

- [ ] Every assigned user is logged with: user id, version, assignment timestamp, app version, country, device, acquisition channel
- [ ] The primary metric and guardrails can be computed from the logs for both versions
- [ ] Test accounts and known bots are flagged so they can be excluded
- [ ] A small dry run (internal users) produces the expected rows

## Monitoring while the test runs

- [ ] Daily sample ratio check, with an alert below p = 0.001
- [ ] Sample ratio check also among users who have not yet reached the change: the two versions are identical for them, so any gap is a data problem
- [ ] Crash and error rates by version
- [ ] No decision on the primary metric before the planned end date

## End of test

- [ ] Export includes all the fields above, one row per user
- [ ] Data issues are recorded in the data issues log before results are shared
