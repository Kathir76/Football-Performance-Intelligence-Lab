import json
import pandas as pd
from pathlib import Path

MATCH_ID = 303596

DATA_PATH = Path("data/raw/statsbomb/data")
event_file = DATA_PATH / "events" / f"{MATCH_ID}.json"

with open(event_file, "r", encoding="utf-8") as file:
    events = json.load(file)

summary = []

for team in ["Barcelona", "Real Madrid"]:

    team_events = [
        event for event in events
        if event.get("team", {}).get("name") == team
    ]

    passes = [
        event for event in team_events
        if event.get("type", {}).get("name") == "Pass"
    ]

    shots = [
        event for event in team_events
        if event.get("type", {}).get("name") == "Shot"
    ]

    goals = sum(
        1 for shot in shots
        if shot.get("shot", {}).get("outcome", {}).get("name") == "Goal"
    )

    summary.append({
        "Team": team,
        "Total_Events": len(team_events),
        "Passes": len(passes),
        "Shots": len(shots),
        "Goals": goals
    })

df = pd.DataFrame(summary)

print("\nMATCH PERFORMANCE SUMMARY")
print("=========================")
print(df.to_string(index=False))

df.to_csv("data/processed/match_summary.csv", index=False)

print("\nMatch summary saved successfully!")