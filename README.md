# Falcon 9 first-stage landings

**Final report** · [View PDF](reports/falcon-9-landings.pdf) · [Download editable PowerPoint](https://github.com/srohitsuryaa21/SpaceX-Capstone/raw/refs/heads/main/reports/falcon-9-landings.pptx)

How well can launch history predict a Falcon 9 first-stage landing? Across 90 flights, Kennedy’s landing rate led Cape Canaveral’s by **17.3 percentage points**. When the comparison starts in 2017, the first year Kennedy appears in the data, the gap falls to **2.3 points**.

[Findings](#landing-trends) · [Dashboard and map](#interactive-views) · [Models](#model-comparison) · [Notebooks](#guide-to-the-analysis) · [Quick start](#quick-start)

## Landing trends

![Annual landing rates from 2010 to 2020, with counts for each year and a gap in 2011](docs/images/annual-landings.png)

The first stage landed successfully on 9 of 25 flights before 2017 and 51 of 65 from 2017 onward. Progress varied from year to year. In 2018, four fewer landings succeeded than in 2017, even though both years had 18 flights.

### Comparing sites over the same years

| Launch site | All flights, 2010–2020 | From 2017 onward |
|:---|---:|---:|
| Cape Canaveral SLC-40 | 33 / 55 · 60.0% | 24 / 32 · 75.0% |
| Kennedy LC-39A | 17 / 22 · 77.3% | 17 / 22 · 77.3% |
| Vandenberg SLC-4E | 10 / 13 · 76.9% | 10 / 11 · 90.9% |

Cape Canaveral hosted 23 flights before Kennedy entered the sample. Excluding those early missions raises its rate from 60% to 75%. Orbit, payload and hardware still differ across sites, and Vandenberg’s later result rests on just 11 flights.

**What counts as a landing?** The course counts 41 drone ship landings, 14 returns to the launch site and five controlled ocean landings. That gives **60 of 90**. Counting only returns to land or a ship gives **55 of 90**. Estimating savings would require inspection records, refurbishment costs and evidence of reuse.

<details>
<summary><strong>Explore flight order and payload by launch site and orbit</strong></summary>

![Four scatter plots comparing landing outcomes across flight number, payload mass, launch site and destination orbit](docs/images/flight-patterns.png)

Every payload above 10,000 kg in this sample launched from Florida. Blue circles mark successful landings and orange crosses mark other outcomes. [Open the exploration notebook](notebooks/04_Exploration.ipynb).

</details>

## Interactive views

The [Dash dashboard](apps/dashboard.py) and [Folium map](apps/launch_map.py) use a separate 56-flight sample. The images below preview the apps. [Run them locally](#run-the-apps) to change filters and inspect flights.

### Dashboard · Landing outcomes by site and payload

Kennedy accounts for **10 of 24 successful landings** across all sites (41.7%). Select Kennedy in the dropdown to see a different measure, its own success rate of **10 in 13 flights** (76.9%). The payload slider filters only the scatter plot.

![Plotly Dash dashboard with all sites selected, a pie chart of 24 successful landings and a payload scatter plot for 56 flights](docs/images/dashboard.png)

### Map · Florida launch sites

Kennedy LC-39A and Cape Canaveral’s Complex 40 sit **6.9 km apart**. Zoom in to expand the clusters of 13 and 33 flights. The purple lines show straight-line distances from Kennedy to nearby landmarks.

![Folium map of Florida’s Space Coast with launch clusters at Kennedy and Cape Canaveral and distances to nearby landmarks](docs/images/florida-launch-sites.png)

Map data © [OpenStreetMap contributors](https://www.openstreetmap.org/copyright).

## Model comparison

The split reserves 18 flights for testing. Each pipeline fits its scaler inside ten-fold cross-validation on the other 72 flights. An always-success prediction gets 12 of 18 right.

| Model | Mean validation accuracy | Test accuracy | False positives |
|---|---:|---:|---:|
| Logistic regression | 80.7% | 15 / 18 | 3 |
| Support vector machine | 84.8% | 15 / 18 | 3 |
| Decision tree | 86.1% | 14 / 18 | 4 |
| Five nearest neighbors | 82.0% | 15 / 18 | 3 |

The tree led in validation but made one extra false positive on the test set. All four models identified all 12 successes. One decision moves test accuracy by 5.6 percentage points, so this comparison offers little basis for declaring a winner.

<details>
<summary><strong>Inspect the four confusion matrices</strong></summary>

![Confusion matrices showing three false positives for logistic regression, SVM and nearest neighbors, and four for the decision tree](docs/images/confusion-matrices.png)

Read each matrix by row for actual outcomes and by column for predictions. The upper-right cell counts flights where the model predicted success but the record showed another outcome.

</details>

For a future launch forecast, reserve the newest missions for testing, reconstruct each booster’s history as of liftoff and measure the cost of predicting a recovery that never happens.

## Guide to the analysis

| Step | Question | Output |
|---|---|---|
| [01 · Collection](notebooks/01_Collection.ipynb) | Which flights meet the single-core, single-payload filters? | API date reconciliation and a separate Wikipedia table extract |
| [02 · Wrangling](notebooks/02_Wrangling.ipynb) | How do label choice and launch era affect the result? | Landing labels, orbit counts and site comparisons |
| [03 · SQL](notebooks/03_SQL.ipynb) | How much payload did missions carry and when did landings succeed? | SQLite queries over the 101-row mission log |
| [04 · Exploration](notebooks/04_Exploration.ipynb) | How do payload, site, orbit and flight order relate to landings? | Scatter plots, annual rates and 80 encoded features |
| [05 · Prediction](notebooks/05_Prediction.ipynb) | Which classifiers perform best on held-out flights? | Grid searches, test scores and confusion matrices |

## Quick start

Use Python 3.12 or later. Run these commands in PowerShell from the repository root.

```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe -m jupyter lab
```

On macOS or Linux use `.venv/bin/python` for the last two commands. Run the notebooks in numerical order with the project kernel. The first run needs internet access. Notebook 02 writes `launches_labeled.csv` and notebook 04 writes `dataset_part_3.csv`. Notebook 05 checks the flight order before fitting. SQL can run independently. After running all five notebooks, use the same Python environment to run `python verify.py` and check the sample sizes, payload bands and model scores against the report.

### Run the apps

Run each command from the repository root in a separate terminal.

```powershell
.\.venv\Scripts\python.exe apps/launch_map.py
.\.venv\Scripts\python.exe apps/dashboard.py
```

Open `apps/Launch_Map.html` in a browser for the map and [localhost on port 8050](http://127.0.0.1:8050) for the dashboard. The map script also writes `apps/distances.csv`.

## Data sources and scope

IBM Skills Network provides distinct extracts for the Applied Data Science Capstone. Keep their denominators separate.

| Source | Scope |
|---|---|
| [SpaceX API snapshot](https://cf-courses-data.s3.us.cloud-object-storage.appdomain.cloud/IBM-DS0321EN-SkillsNetwork/datasets/API_call_spacex_api.json) and [enriched flights](https://cf-courses-data.s3.us.cloud-object-storage.appdomain.cloud/IBM-DS0321EN-SkillsNetwork/datasets/dataset_part_1.csv) | 107 raw records, 90 modeling rows through November 2020. The prepared mass field already includes imputation. |
| [Archived Wikipedia table](https://en.wikipedia.org/w/index.php?title=List_of_Falcon_9_and_Falcon_Heavy_launches&oldid=1027686922) | Independent reference including Falcon Heavy. Table contributors and history appear on Wikipedia. |
| [SQL log](https://cf-courses-data.s3.us.cloud-object-storage.appdomain.cloud/IBM-DS0321EN-SkillsNetwork/labs/module_2/data/Spacex.csv) | 101 dated missions through December 2020. Mission outcome and landing outcome are separate fields. |
| [Map](https://cf-courses-data.s3.us.cloud-object-storage.appdomain.cloud/IBM-DS0321EN-SkillsNetwork/datasets/spacex_launch_geo.csv) and [dashboard](https://cf-courses-data.s3.us.cloud-object-storage.appdomain.cloud/IBM-DS0321EN-SkillsNetwork/datasets/spacex_launch_dash.csv) | 56 flights with four site labels. The two Cape Canaveral labels refer to the same complex. |

The repository includes executed notebooks. Raw extracts, generated tables, local databases and HTML exports stay on the machine that runs the analysis.
