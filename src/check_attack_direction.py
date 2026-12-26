
import json
import pandas as pd
from pathlib import Path

EVENTS_FILE = Path("data/raw/statsbomb/data/events/303596.json")

with open(EVENTS_FILE, "r", encoding="utf-8") as file:
    events = json.load(file)

shot_data = []

for event in events:
    if event.get("type", {}).get("name") != "Shot":
        continue

    team = event.get("team", {}).get("name")
    period = event.get("period")
    start = event.get("location")
    shot = event.get("shot", {})
    end = shot.get("end_location")

    if not team or not period or not start or not end:
        continue

    shot_data.append({
        "Team": team,
        "Period": period,
        "Start_X": start[0],
        "End_X": end[0],
        "Outcome": shot.get("outcome", {}).get("name")
    })

df = pd.DataFrame(shot_data)

print("=" * 65)
print("SHOT COORDINATE DIRECTION VALIDATION")
print("=" * 65)

print("\nSHOT COORDINATES BY TEAM AND PERIOD")

summary = (
    df.groupby(["Period", "Team"])
    .agg(
        Shots=("End_X", "count"),
        Average_Start_X=("Start_X", "mean"),
        Average_End_X=("End_X", "mean"),
        Minimum_End_X=("End_X", "min"),
        Maximum_End_X=("End_X", "max")
    )
    .round(2)
    .reset_index()
)

print(summary.to_string(index=False))

print("\nINDIVIDUAL SHOT END LOCATIONS")
print(df[["Period", "Team", "Start_X", "End_X", "Outcome"]].to_string(index=False))
