"""Run python dashboard.py with dash, pandas, and plotly installed."""

from pathlib import Path
import pandas as pd
import plotly.express as px
from dash import Dash, Input, Output, dcc, html

path = Path(__file__).with_name("spacex_launch_dash.csv")
df = pd.read_csv(
    path
    if path.exists()
    else "https://cf-courses-data.s3.us.cloud-object-storage.appdomain.cloud/IBM-DS0321EN-SkillsNetwork/datasets/spacex_launch_dash.csv"
)
site, mass, booster = "Launch Site", "Payload Mass (kg)", "Booster Version Category"
sites = sorted(df[site].unique())
colors = ["#056a78", "#e47735", "#4e63b1", "#ae507b"]
app = Dash(__name__, title="SpaceX launch records")
app.layout = html.Main(
    [
        html.H1("Falcon 9 landing outcomes"),
        html.P(
            "IBM Skills Network · 56 flights · Select a site to compare successful landings with other outcomes."
        ),
        dcc.Dropdown(
            id="site-dropdown",
            options=[{"label": "All sites", "value": "ALL"}]
            + [{"label": s, "value": s} for s in sites],
            value="ALL",
            clearable=False,
            style={"maxWidth": "430px"},
        ),
        dcc.Graph(id="success-pie-chart"),
        html.H3("Payload range (kg) · scatter plot only"),
        dcc.RangeSlider(
            id="payload-slider",
            min=0,
            max=10000,
            step=100,
            value=[0, 10000],
            marks={i: f"{i:,}" for i in range(0, 10001, 1000)},
            tooltip={"placement": "bottom"},
        ),
        dcc.Graph(id="success-payload-scatter-chart"),
    ],
    style={
        "maxWidth": "1080px",
        "margin": "auto",
        "fontFamily": "Arial",
        "color": "#16334b",
        "padding": "20px",
    },
)


def subset(value):
    return df if value == "ALL" else df[df[site] == value]


@app.callback(Output("success-pie-chart", "figure"), Input("site-dropdown", "value"))
def pie(value):
    data = subset(value)
    if value == "ALL":
        counts = data.groupby(site)["class"].sum()
        title = "Successful landings by launch site"
    else:
        counts = data["class"].value_counts().reindex([1, 0], fill_value=0)
        counts.index = ["Success", "Failure or no recorded success"]
        title = f"{value} | Landing outcomes"
    fig = px.pie(
        names=counts.index,
        values=counts.values,
        title=title,
        color_discrete_sequence=colors,
    )
    fig.update_traces(textinfo="value+percent", textposition="inside", sort=False)
    return fig.update_layout(height=420, showlegend=True, margin=dict(t=60, b=20))


@app.callback(
    Output("success-payload-scatter-chart", "figure"),
    Input("site-dropdown", "value"),
    Input("payload-slider", "value"),
)
def scatter(value, limits):
    data = subset(value)
    data = data[data[mass].between(*limits)]
    fig = px.scatter(
        data,
        x=mass,
        y="class",
        color=booster,
        hover_data=[site, "Flight Number"],
        title=f"Payload and landing outcome, {len(data)} flights",
        labels={"class": "Landing outcome", booster: "Booster"},
        template="plotly_white",
        color_discrete_map=dict(
            zip(sorted(df[booster].unique()), colors + ["#886f28"])
        ),
    )
    fig.update_traces(marker=dict(size=12, opacity=0.75))
    fig.update_yaxes(
        tickvals=[0, 1], ticktext=["Other (0)", "Success (1)"], range=[-0.2, 1.2]
    )
    fig.update_xaxes(range=[-200, 10200])
    if data.empty:
        fig.add_annotation(
            text="No flights in this range", x=5000, y=0.5, showarrow=False
        )
    return fig.update_layout(height=325)


if __name__ == "__main__":
    app.run(debug=False)
