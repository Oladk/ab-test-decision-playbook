# Experiment plan template

Fill this in and get it agreed **before** launch. Results are read against this plan, not against what looks good afterwards.

## 1. The change

- What changes for the user:
- Who is in the test (new users only, a country, a platform):
- Owner (Product):

## 2. Hypothesis

> If we [change], then [metric] will [go up / go down] by about [size], because [reason].

## 3. Metrics

| Role | Metric | Definition (link to the metric definitions) | Expected direction |
|---|---|---|---|
| Primary (one only) | | | |
| Guardrail | | | Must not drop |
| Guardrail | | | Must not drop |

## 4. Design

- Unit of randomization (user, device, session):
- Split (usually 50/50):
- Significance level (usually 5%, two-sided):
- Power (usually 80%):
- Baseline rate of the primary metric:
- Smallest effect worth acting on:
- Users needed per group:
- Expected duration (users needed / daily eligible users), rounded up to full weeks:

## 5. Decision rule (written before launch)

- Ship if:
- Do not ship if:
- If not conclusive:

## 6. Health checks during the test (no decision on these)

- Split close to plan (sample ratio check every day)
- No crash or error spike in one version
- Logging complete for both versions

## 7. Segments

Only segments known **before** assignment (country, device, channel, install date), listed here before launch. Anything else is exploration, not evidence.

## 8. Sign-off

| Team | Name | Date |
|---|---|---|
| Product | | |
| Data | | |
| Engineering | | |
