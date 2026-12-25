"""Run with python launch_map.py after installing pandas and folium."""

from pathlib import Path
from math import radians, sin, cos, asin, sqrt
import folium
from folium.plugins import MarkerCluster, MousePosition, MeasureControl
import pandas as pd

root = Path(__file__).resolve().parent
path = root / "spacex_launch_geo.csv"
df = pd.read_csv(
    path
    if path.exists()
    else "https://cf-courses-data.s3.us.cloud-object-storage.appdomain.cloud/IBM-DS0321EN-SkillsNetwork/datasets/spacex_launch_geo.csv"
)
sites = df.groupby("Launch Site")[["Lat", "Long"]].first()
m = folium.Map(
    location=[32, -100], zoom_start=4, control_scale=True, tiles="OpenStreetMap"
)
pads = folium.FeatureGroup(name="Launch sites").add_to(m)
cluster = MarkerCluster(
    overlay=True,
    name="Flights • zoom and click to expand",
    options={"maxClusterRadius": 40},
).add_to(m)
for name, row in sites.iterrows():
    group = df[df["Launch Site"] == name]
    count = int(group["class"].sum())
    detail = f"{name} | {count} successes, {len(group) - count} other outcomes"
    folium.Circle(
        row.tolist(), radius=900, color="#136596", fill=True, tooltip=detail
    ).add_to(pads)
    folium.Marker(
        row.tolist(),
        popup=detail,
        tooltip=name,
        icon=folium.Icon(color="blue", icon="info-sign"),
    ).add_to(pads)
for _, row in df.iterrows():
    ok = row["class"] == 1
    text = f"Flight {row['Flight Number']} · {row['Date']}<br>{row['Launch Site']}<br>{row['Landing Outcome']}"
    folium.Marker(
        [row.Lat, row.Long],
        popup=text,
        tooltip=text,
        icon=folium.Icon(color="green" if ok else "red", icon="ok" if ok else "remove"),
    ).add_to(cluster)


def km(a, b):
    lat, lon = map(radians, a)
    y, x = map(radians, b)
    h = sin((lat - y) / 2) ** 2 + cos(lat) * cos(y) * sin((lon - x) / 2) ** 2
    return 12742 * asin(sqrt(h))


# Approximate map reference points. These are not routes or nearest boundaries.
origin = sites.loc["KSC LC-39A"].tolist()
references = {
    "KSC Visitor Complex": [28.5234, -80.6818],
    "Titusville center": [28.6122, -80.8076],
    "Cocoa Beach center": [28.3200, -80.6076],
    "CCAFS LC-40": sites.loc["CCAFS LC-40"].tolist(),
}
lines = folium.FeatureGroup(name="Approximate distances from KSC LC-39A").add_to(m)
records = []
for name, point in references.items():
    distance = km(origin, point)
    label = f"KSC LC-39A to {name} · {distance:.2f} km"
    records.append([name, *point, round(distance, 2)])
    folium.PolyLine(
        [origin, point], tooltip=label, color="#803b99", dash_array="6 5"
    ).add_to(lines)
    folium.CircleMarker(
        point, radius=6, color="#803b99", fill=True, tooltip=label, popup=label
    ).add_to(lines)
pd.DataFrame(
    records, columns=["From KSC LC-39A to", "Latitude", "Longitude", "Distance (km)"]
).to_csv(root / "distances.csv", index=False)
m.fit_bounds(sites.values.tolist(), padding=(60, 60))
MousePosition().add_to(m)
MeasureControl(primary_length_unit="kilometers").add_to(m)
folium.LayerControl(collapsed=False).add_to(m)
m.get_root().html.add_child(
    folium.Element("""<aside style="position:fixed;bottom:40px;left:16px;z-index:1000;background:white;padding:14px;font:14px/1.6 Arial;color:#153247;border-radius:6px">
<b>Falcon 9 · Landing outcomes</b><br><span style="color:green">● Success</span> &nbsp; <span style="color:#ba3727">● Failure or no success recorded</span>
<br>Blue pins mark sites. Click a cluster to expand flights.<br>Purple lines show straight-line distances from KSC.<br>IBM Skills Network · 56 launches</aside>""")
)
assert len(cluster._children) == len(df) == 56 and len(sites) == 4
m.save(str(root / "Launch_Map.html"))
