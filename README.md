# A/B test decision playbook: should we move the gate?

A product team changed one thing in a mobile game and ran an A/B test on 90,189 new players. This repository goes from the raw test export to a decision a manager can sign. It checks the experiment first, then reads the results, sizes the impact, and writes the recommendation.

*Short on time? The [one-page summary](docs/one_page_summary.md) takes two minutes.*

**Decision: keep the first gate at level 30.** Moving it to level 40 lowered day-7 retention by 0.82 points (19.02% to 18.20%, p = 0.0016) and improved no other metric. The test had a split problem: the treatment group holds 789 more players than the control group (50.4% of players instead of 50%). The decision survives it: without the surplus players the drop is 0.50 to 0.69 points, and no scenario favors the later gate.

![Day-1 and day-7 retention by version](reports/figures/retention_by_group.png)

**En bref (français).** Le test porte sur 90 189 nouveaux joueurs. Avec la porte au niveau 40, la rétention à 7 jours baisse de 0,82 point. Le groupe « porte au niveau 40 » compte 789 joueurs de plus que le groupe « niveau 30 » (50,4 % au lieu de 50 %), peut-être des doublons ou des comptes de test : sans les joueurs en surplus, la baisse va de 0,50 à 0,69 point, et aucun scénario ne donne l'avantage à la porte au niveau 40. Recommandation : garder la porte au niveau 30, qui est la version actuelle. Détails : [note de décision](docs/decision_memo_fr.md).

**Livrables (français) :** [présentation](livrables/Test_AB_deplacer_la_porte.pdf) ([PowerPoint](livrables/Test_AB_deplacer_la_porte.pptx)) et [note d'une page](livrables/Note_decision_test_AB.pdf), produites par [`scripts/construire_livrables.py`](scripts/construire_livrables.py) à partir de [`reports/chiffres_cles.csv`](reports/chiffres_cles.csv).

## Key results

| | Gate at level 30 (control) | Gate at level 40 (treatment) | Difference |
|---|---|---|---|
| Players | 44,700 | 45,489 | +789 in treatment (p = 0.0086) |
| Day-7 retention (primary) | 19.02% | 18.20% | -0.82 pts, 95% CI -1.33 to -0.31 |
| Day-1 retention (guardrail) | 44.82% | 44.23% | -0.59 pts, not conclusive |
| Median rounds, first 14 days (guardrail) | 17 | 16 | not conclusive (p = 0.050) |

1. **The split is off, and the check goes further than the usual test.** The treatment group has 789 more players than the control group (50.4% instead of 50%, p = 0.0086). Among players with fewer than 20 rounds, for whom both versions are the same game, it also holds more low-engagement players (54.5% vs 53.6%, p = 0.006). The gate cannot cause that, so the likely cause is extra players in the treatment group, flagged to Data Engineering.
2. **The decision survives it.** Removing those players under scenarios unfavorable to the conclusion leaves a drop of 0.50 to 0.69 points (p from 0.008 to 0.056). The estimate stays negative in every scenario; in the worst one, the 95% interval just includes zero. A bootstrap gives the same interval as the z-test.
3. **Where the drop sits.** The treatment group has fewer players who come back on both day 1 and day 7 (-0.63 points) and more who come back on neither day (+0.78 points). That fits an effect of the gate, but also the extra low-engagement players. A forced break that keeps players from tiring of the game is a hypothesis for Game Design to test, not a finding.
4. **The test could see a drop of 0.73 points or more.** A drop of 0.5 points would have been caught only half of the time. Detecting 0.5 points needs about 96,000 players per group.
5. **It matters in practice.** About 500 to 820 fewer day-7 players per 100,000 installs. With the observed drop, each day-7 player costs 4.5% more to acquire.
6. **Two common mistakes are shown with numbers.** Stopping a test at the first good-looking day raised false alarms from 5.6% to 26.5% in a simulation. Splitting results by rounds played (a variable the change itself affects) tells a misleading story.

## The case

Cookie Cats is a free-to-play puzzle game. At some levels a gate blocks the player, who must wait or pay to continue. The team moved the first gate from level 30 to level 40 and assigned new players at random to one version. The question from Product: **roll out the gate at level 40, or keep it at level 30?**

The same method applies to any product change with a yes/no outcome: a new checkout step, a pricing page, an onboarding screen, a payment method shown first.

## Who reads what

| Team | Start here |
|---|---|
| Leadership | [One-page note](livrables/Note_decision_test_AB.pdf) and [deck](livrables/Test_AB_deplacer_la_porte.pdf) (French), [decision memo (French)](docs/decision_memo_fr.md), section "Decision" of [notebook 4](notebooks/04_what_it_costs_and_the_decision.ipynb) |
| Game Design / Product | [Notebook 2](notebooks/02_did_retention_change_and_why.ipynb), [stakeholder briefs](docs/stakeholder_briefs.md) |
| Live Ops | Follow-up plan in [notebook 4](notebooks/04_what_it_costs_and_the_decision.ipynb) |
| Data Engineering | [Notebook 0](notebooks/00_first_look_at_the_data.ipynb), [notebook 1](notebooks/01_can_we_trust_the_test.ipynb), [data issues log](docs/data_issues_log.md), [pre-launch checklist](docs/pre_launch_checklist.md) |
| Monetization, User Acquisition, Finance | Impact sizing in [notebook 4](notebooks/04_what_it_costs_and_the_decision.ipynb) |
| Data team | [Notebook 3](notebooks/03_how_sure_are_we.ipynb), [notebook 5](notebooks/05_two_common_mistakes.ipynb), [experiment template](docs/experiment_template.md) |

## Notebooks

| # | Question | Main output |
|---|---|---|
| [0](notebooks/00_first_look_at_the_data.ipynb) | What is in the export, and is it consistent? | Structure, consistency checks (asserts), distribution of rounds |
| [1](notebooks/01_can_we_trust_the_test.ipynb) | Can we trust the test? | Split check, groups before any gate, sensitivity of the result |
| [2](notebooks/02_did_retention_change_and_why.ipynb) | Did retention change, and why? | Primary metric, guardrails, where the drop sits |
| [3](notebooks/03_how_sure_are_we.ipynb) | How sure are we? | Bootstrap, minimum detectable effect, power curve |
| [4](notebooks/04_what_it_costs_and_the_decision.ipynb) | What does it cost, and what do we decide? | Players and money at stake, decision, follow-up plan |
| [5](notebooks/05_two_common_mistakes.ipynb) | Which mistakes to avoid? | Peeking simulation, split by a post-change variable |

## Method

```mermaid
flowchart LR
    A[Raw export<br/>1 row per player] --> B[Load in DuckDB<br/>sql/01_load_raw.sql]
    B --> C[Health checks<br/>split, groups before the gate]
    C --> D[Primary metric,<br/>guardrails and why]
    D --> E[Confidence and power<br/>bootstrap, MDE]
    E --> F[Impact sizing]
    F --> G[Decision and<br/>follow-up plan]
```

- Data is loaded, checked and extracted in **SQL** (DuckDB): one file per query in [`sql/`](sql), printed in the notebooks. Python (pandas, scipy, statsmodels, matplotlib) does the statistics and charts.
- Statistics use standard, well-known tests from `scipy` and `statsmodels`: chi-square for the split, two-proportion z-test with confidence interval, Mann-Whitney for skewed engagement data, bootstrap, power calculation.
- Metrics, decision rule and significance level are written in the [project charter](docs/project_charter.md) and [metric definitions](docs/metric_definitions.md).

## Repository map

```
├── notebooks/        6 notebooks, to read in order (executed, with outputs)
├── sql/              load, health checks, extractions used by the notebooks
├── docs/             charter, metric definitions, data issues, stakeholder briefs,
│                     decision memo (FR), experiment template, pre-launch checklist
├── reports/figures/  charts used in this README
└── scripts/          data download and full rerun
```

## How to rerun

```bash
python -m venv .venv              # macOS or Linux: python3 -m venv .venv
.venv\Scripts\Activate.ps1        # Windows PowerShell (cmd: .venv\Scripts\activate.bat; macOS or Linux: source .venv/bin/activate)
pip install -r requirements.txt
python scripts/run_all.py         # downloads the data, then executes the 6 notebooks
```

The download uses the Kaggle API, which needs a free Kaggle account and an API token ([instructions](https://www.kaggle.com/docs/api)). Random steps use fixed seeds, so a rerun gives the same numbers.

## Limits

- This is a public dataset, widely used for practice.
- The export has no revenue, country, device, channel or install date. Money figures are illustrative and based on stated assumptions, and no segment results are reported.
- Only day-1 and day-7 retention are available. Long-term effects are not visible.
- The exact definition of the retention flags is not documented: 87 players with no round at all are flagged as back on day 1 (notebook 0).
- The cause of the split gap is unknown. The sensitivity scenarios are what-if cases, not estimates.

## Data

Mobile Games A/B Testing (Cookie Cats), published on Kaggle by Yufeng Sui, originally from a DataCamp project: <https://www.kaggle.com/datasets/yufengsui/mobile-games-ab-testing>. No license is stated on the dataset page. The data is not included in this repository and is downloaded from the source by `scripts/get_data.py`.

Code and documentation: MIT License.

## Author

Ronald Oladé Dossou-Kohi, data analyst, Cotonou. [LinkedIn](https://www.linkedin.com/in/ronald-dossoukohi) · [GitHub](https://github.com/Oladk)
