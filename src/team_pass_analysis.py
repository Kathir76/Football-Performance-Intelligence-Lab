import json
import pandas as pd
from pathlib import Path

MATCH_ID = 303596

DATA_PATH = Path("data/raw/statsbomb/data")
event_file = DATA_PATH / "events" / f"{MATCH_ID}.json"

with open(event_file, "r", encoding="utf-8") as file:
    events = json.load(file)

pass_records = []

for event in events:
    if event.get("type", {}).get("name") == "Pass":
        pass_records.append({
            "Team": event.get("team", {}).get("name"),
            "Player": event.get("player", {}).get("name"),
            "Pass Outcome": event.get("pass", {}).get("outcome", {}).get("name", "Complete")
        })

df = pd.DataFrame(pass_records)

team_summary = (
    df.groupby("Team")
    .agg(
        Total_Passes=("Player", "count"),
        Unique_Players=("Player", "nunique")
    )
    .reset_index()
)

print("\nTEAM PASS ANALYSIS")
print("==================")
print(team_summary.to_string(index=False))

print("\nTOTAL PASSES:", len(df))