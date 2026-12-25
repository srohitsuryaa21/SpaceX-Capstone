# Falcon 9 first-stage landings

**Final report** · [View PDF](reports/falcon-9-landings.pdf) · [Download editable PowerPoint](https://github.com/srohitsuryaa21/SpaceX-Capstone/raw/refs/heads/main/reports/falcon-9-landings.pptx)

**How much does the launch site tell us about a Falcon 9 landing?** In the full sample, Kennedy leads Cape Canaveral by 17.3 percentage points. Compare the years when both sites were active and that lead shrinks to 2.3 points. The comparison changes because Cape Canaveral hosted many of the earliest flights.

[Explore the data](notebooks/04_Exploration.ipynb) · [Review model errors](notebooks/05_Prediction.ipynb) · [Run the apps](#interactive-views) · [Reproduce the analysis](#quick-start)

## What the flights show

| Launch site | All flights, 2010–2020 | From 2017 onward |
|:---|---:|---:|
| Cape Canaveral SLC-40 | 33 / 55 · 60.0% | 24 / 32 · 75.0% |
| Kennedy LC-39A | 17 / 22 · 77.3% | 17 / 22 · 77.3% |
| Vandenberg SLC-4E | 10 / 13 · 76.9% | 10 / 11 · 90.9% |

Kennedy first appears in 2017. Restricting the comparison to a shared period still leaves differences in orbit, payload and hardware. Vandenberg’s later rate rests on just eleven flights.

**What counts as success?** The IBM label includes 41 drone ship landings, 14 returns to the launch site and five controlled ocean landings. That gives 60 successes in 90 flights. Counting only returns to land or a ship gives 55 in 90. A pricing model would also need inspection records, refurbishment costs and evidence of subsequent reuse.

## Guide to the analysis

| Step | Question | Output |
|---|---|---|
| [01 · Collection](notebooks/01_Collection.ipynb) | Which flights meet the single-core, single-payload filters? | API date reconciliation and a separate Wikipedia table extract |
| [02 · Wrangling](notebooks/02_Wrangling.ipynb) | How do label choice and launch era affect the result? | Landing labels, orbit counts and site comparisons |
| [03 · SQL](notebooks/03_SQL.ipynb) | How much payload did missions carry and when did landings succeed? | SQLite queries over the 101-row mission log |
| [04 · Exploration](notebooks/04_Exploration.ipynb) | How do payload, site, orbit and flight order relate to landings? | Scatter plots, annual rates and 80 encoded features |
| [05 · Prediction](notebooks/05_Prediction.ipynb) | Which classifiers perform best on held-out flights? | Grid searches, test scores and confusion matrices |

## Model comparison

The split reserves 18 flights for testing. Each pipeline fits its scaler inside ten-fold cross-validation on the other 72 flights. An always-success prediction gets 12 of 18 right.

| Model | Mean validation accuracy | Test accuracy | False positives |
|---|---:|---:|---:|
| Logistic regression | 80.7% | 15 / 18 | 3 |
| Support vector machine | 84.8% | 15 / 18 | 3 |
| Decision tree | 86.1% | 14 / 18 | 4 |
| Five nearest neighbors | 82.0% | 15 / 18 | 3 |

The tree led in validation but made one extra false positive on the test set. All four models identified all 12 successes. One decision moves test accuracy by 5.6 percentage points, so this comparison offers little basis for declaring a winner.

**Before forecasting a future flight**, hold out the latest missions, reconstruct each booster’s history as of launch, fit missing-value replacements inside each fold and measure the cost of predicting a recovery that never happens.

## Quick start

Use Python 3.12 or later. Run these commands in PowerShell from the repository root.

```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe -m jupyter lab
```

On macOS or Linux use `.venv/bin/python` for the last two commands. Run the notebooks in numerical order with the project kernel. The first run needs internet access. Notebook 02 writes `launches_labeled.csv` and notebook 04 writes `dataset_part_3.csv`. Notebook 05 checks the flight order before fitting. SQL can run independently. After running all five notebooks, use the same Python environment to run `python verify.py` and check the sample sizes, payload bands and model scores against the report.

## Interactive views

Run each command from the repository root in a separate terminal.

```powershell
.\.venv\Scripts\python.exe apps/launch_map.py
.\.venv\Scripts\python.exe apps/dashboard.py
```

- **[Folium map](apps/launch_map.py)** — Open `apps/Launch_Map.html`. Zoom into Florida and expand a cluster to inspect individual outcomes. Purple lines show straight-line distances from Kennedy. The script also writes `apps/distances.csv`.
- **[Plotly Dash](apps/dashboard.py)** — Visit [localhost on port 8050](http://127.0.0.1:8050). The all-sites view shows each site’s share of successful landings. Select Kennedy to change the denominator from 24 successes across all sites to 13 Kennedy flights. The payload slider filters the scatter plot only.

## Data sources and scope

IBM Skills Network provides distinct extracts for the Applied Data Science Capstone. Keep their denominators separate.

| Source | Scope |
|---|---|
| [SpaceX API snapshot](https://cf-courses-data.s3.us.cloud-object-storage.appdomain.cloud/IBM-DS0321EN-SkillsNetwork/datasets/API_call_spacex_api.json) and [enriched flights](https://cf-courses-data.s3.us.cloud-object-storage.appdomain.cloud/IBM-DS0321EN-SkillsNetwork/datasets/dataset_part_1.csv) | 107 raw records, 90 modeling rows through November 2020. The prepared mass field already includes imputation. |
| [Archived Wikipedia table](https://en.wikipedia.org/w/index.php?title=List_of_Falcon_9_and_Falcon_Heavy_launches&oldid=1027686922) | Independent reference including Falcon Heavy. Table contributors and history appear on Wikipedia. |
| [SQL log](https://cf-courses-data.s3.us.cloud-object-storage.appdomain.cloud/IBM-DS0321EN-SkillsNetwork/labs/module_2/data/Spacex.csv) | 101 dated missions through December 2020. Mission outcome and landing outcome are separate fields. |
| [Map](https://cf-courses-data.s3.us.cloud-object-storage.appdomain.cloud/IBM-DS0321EN-SkillsNetwork/datasets/spacex_launch_geo.csv) and [dashboard](https://cf-courses-data.s3.us.cloud-object-storage.appdomain.cloud/IBM-DS0321EN-SkillsNetwork/datasets/spacex_launch_dash.csv) | 56 flights with four site labels. The two Cape Canaveral labels refer to the same complex. |

The repository includes executed notebooks. Raw extracts, generated tables, local databases and HTML exports stay on the machine that runs the analysis.

