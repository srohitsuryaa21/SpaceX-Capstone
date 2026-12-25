"""Run after the five notebooks to reconcile the report with its source tables."""

from pathlib import Path
import pandas as pd

root = Path(__file__).resolve().parent
work = root / "notebooks"
base = "https://cf-courses-data.s3.us.cloud-object-storage.appdomain.cloud/IBM-DS0321EN-SkillsNetwork/"


def verify():
    flights = pd.read_csv(work / "launches_labeled.csv", parse_dates=["Date"])
    assert (len(flights), flights.Class.sum()) == (90, 60)
    assert flights.Outcome.isin(["True RTLS", "True ASDS"]).sum() == 55
    for period in [flights, flights[flights.Date.dt.year >= 2017]]:
        print(period.groupby("LaunchSite").Class.agg(["sum", "size", "mean"]))
    sql = pd.read_csv(
        work / "Spacex.csv"
        if (work / "Spacex.csv").exists()
        else base + "labs/module_2/data/Spacex.csv"
    ).dropna(subset=["Date"])
    assert len(sql) == 101 and sql.PAYLOAD_MASS__KG_.sum() == 619967
    assert sql.loc[sql.Customer == "NASA (CRS)", "PAYLOAD_MASS__KG_"].sum() == 45596
    dash = pd.read_csv(base + "datasets/spacex_launch_dash.csv")
    assert len(dash) == 56 and dash["class"].sum() == 24
    bands = pd.cut(dash["Payload Mass (kg)"], [-1, 2000, 4000, 6000, 10000])
    counts = dash.groupby(bands, observed=True)["class"].agg(["sum", "size"])
    print(counts)
    assert counts.values.tolist() == [[3, 13], [13, 21], [5, 13], [3, 9]]
    scores = pd.read_csv(work / "prediction_results.csv")
    print(scores[["Model", "CV accuracy", "Correct", "Test accuracy"]])
    assert sorted(scores.Correct) == [14, 15, 15, 15], (
        "Review differences in model results and library versions."
    )
    print("All report checks passed.")


if __name__ == "__main__":
    verify()
