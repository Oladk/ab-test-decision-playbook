# A/B test decision playbook: should we move the gate?

A product team changed one thing in a mobile game and ran an A/B test on 90,189 new players. This repository goes from the raw test export to a decision a manager can sign. It checks the experiment first, then reads the results, sizes the impact, and writes the recommendation.

**Decision: keep the first gate at level 30. Moving it to level 40 lowered day-7 retention by 0.82 points (19.02% to 18.20%, p = 0.0016) and did not improve any other metric.**

![Day-1 and day-7 retention by version](reports/figures/retention_by_group.png)

Version française pour la direction : [note de décision](docs/decision_memo_fr.md)

## Key results

| | Gate at level 30 (control) | Gate at level 40 (treatment) | Difference |
|---|---|---|---|
| Players | 44,700 | 45,489 | |
| Day-7 retention (primary) | 19.02% | 18.20% | -0.82 pts, 95% CI -1.33 to -0.31 |
| Day-1 retention (guardrail) | 44.82% | 44.23% | -0.59 pts, not conclusive |
| Median rounds, first 14 days (guardrail) | 17 | 16 | not conclusive (p = 0.050) |

1. **The test can be trusted, with one flag.** No duplicates, no missing values. The split is 49.56/50.44 (p = 0.0086), not an alarm but sent to Data Engineering to check.
2. **The drop is real.** A bootstrap gives the same interval as the z-test. Only 2 of 2,000 resamples favor the later gate.
3. **The test was big enough.** It could detect a drop of 0.73 points or more, so the result is not a lucky reading.
4. **It matters in practice.** About 820 fewer day-7 players per 100,000 installs. Each day-7 player costs 4.5% more to acquire.
5. **Two common mistakes are shown with numbers.** Stopping a test at the first good-looking day raised false alarms from 5.6% to 26.5% in a simulation. Splitting results by rounds played (a variable the change itself affects) gives a misleading story.

## The case

Cookie Cats is a free-to-play puzzle game. At some levels a gate blocks the player, who must wait or pay to continue. The team moved the first gate from level 30 to level 40 and assigned new players at random to one version. The question from Product: **keep the change or not?**

The same method applies to any product change with a yes/no outcome: a new checkout step, a pricing page, an onboarding screen, a payment method shown first.

## Who reads what

| Team | Start here |
|---|---|
| Leadership | [Decision memo (French)](docs/decision_memo_fr.md), section "Decision" of [notebook 4](notebooks/04_impact_and_decision.ipynb) |
| Game Design / Product | [Notebook 2](notebooks/02_primary_and_guardrails.ipynb), [stakeholder briefs](docs/stakeholder_briefs.md) |
| Live Ops | Follow-up plan in [notebook 4](notebooks/04_impact_and_decision.ipynb) |
| Data Engineering | [Notebook 1](notebooks/01_experiment_health.ipynb), [data issues log](docs/data_issues_log.md), [pre-launch checklist](docs/pre_launch_checklist.md) |
| Monetization, User Acquisition, Finance | Impact sizing in [notebook 4](notebooks/04_impact_and_decision.ipynb) |
| Data team | [Notebook 3](notebooks/03_confidence_and_power.ipynb), [notebook 5](notebooks/05_common_mistakes.ipynb), [experiment template](docs/experiment_template.md) |

## Method

```mermaid
flowchart LR
    A[Raw export<br/>1 row per player] --> B[Load in DuckDB<br/>sql/01_load_raw.sql]
    B --> C[Health checks<br/>split, duplicates, outliers]
    C --> D[Primary metric<br/>and guardrails]
    D --> E[Confidence and power<br/>bootstrap, MDE]
    E --> F[Impact sizing]
    F --> G[Decision and<br/>follow-up plan]
```

- Data is loaded and aggregated in **SQL** (DuckDB). The queries are in [`sql/`](sql) and are printed in the notebooks.
- Statistics use standard, well-known tests from `scipy` and `statsmodels`: chi-square for the split, two-proportion z-test with confidence interval, Mann-Whitney for skewed engagement data, bootstrap, power calculation.
- Metrics, decision rule and significance level are written in the [project charter](docs/project_charter.md) and [metric definitions](docs/metric_definitions.md).

## Repository map

```
├── notebooks/        5 notebooks, to read in order (executed, with outputs)
├── sql/              load, health checks and group metrics
├── docs/             charter, metric definitions, data issues, stakeholder briefs,
│                     decision memo (FR), experiment template, pre-launch checklist
├── reports/figures/  charts used in this README
└── scripts/          data download and full rerun
```

## How to rerun

```bash
python -m venv .venv
.venv/Scripts/activate            # Windows. On macOS or Linux: source .venv/bin/activate
pip install -r requirements.txt
python scripts/run_all.py         # downloads the data, then executes the 5 notebooks
```

The download uses the Kaggle API, which needs a free Kaggle account and an API token ([instructions](https://www.kaggle.com/docs/api)). Random steps use fixed seeds, so a rerun gives the same numbers.

## Limits

- This is a public dataset, widely used for practice. The value here is in the process: checking the test before reading it, fixing the decision rule in advance, sizing the impact and writing a decision for non-technical readers.
- The export has no revenue, country, device, channel or install date. Money figures are illustrative and based on stated assumptions, and no segment results are reported.
- Only day-1 and day-7 retention are available. Long-term effects are not visible.

## Data

Mobile Games A/B Testing (Cookie Cats), published on Kaggle by Yufeng Sui, originally from a DataCamp project: <https://www.kaggle.com/datasets/yufengsui/mobile-games-ab-testing>. No license is stated on the dataset page. The data is not included in this repository and is downloaded from the source by `scripts/get_data.py`.

Code and documentation: MIT License.

## Author

Ronald Oladé Dossou-Kohi, data analyst, Cotonou. [LinkedIn](https://www.linkedin.com/in/ronald-dossoukohi) · [GitHub](https://github.com/Oladk)
