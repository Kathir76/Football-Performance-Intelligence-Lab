import json
import pandas as pd
from pathlib import Path

MATCH_ID = 303596

DATA_PATH = Path("data/raw/statsbomb/data")
event_file = DATA_PATH / "events" / f"{MATCH_ID}.json"

with open(event_file, "r", encoding="utf-8") as file:
    events = json.load(file)

shots = []

for event in events:
    if event.get("type", {}).get("name") == "Shot":
        shots.append({
            "Team": event.get("team", {}).get("name"),
            "Player": event.get("player", {}).get("name"),
            "Outcome": event.get("shot", {}).get("outcome", {}).get("name")
        })

df = pd.DataFrame(shots)

shot_summary = df.groupby("Team").agg(
    Total_Shots=("Player", "count"),
    Unique_Shooters=("Player", "nunique")
).reset_index()

print("\nTEAM SHOT ANALYSIS")
print("==================")
print(shot_summary.to_string(index=False))

print("\nTOTAL SHOTS:", len(df))

print("\nSHOT OUTCOMES")
print("=============")
print(df.groupby(["Team", "Outcome"]).size().unstack(fill_value=0))