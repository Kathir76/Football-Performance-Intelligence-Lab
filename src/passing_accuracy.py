import json
import pandas as pd
from pathlib import Path

MATCH_ID = 303596

DATA_PATH = Path("data/raw/statsbomb/data")
event_file = DATA_PATH / "events" / f"{MATCH_ID}.json"

with open(event_file, "r", encoding="utf-8") as file:
    events = json.load(file)

passes = []

for event in events:
    if event.get("type", {}).get("name") == "Pass":
        passes.append({
            "Team": event.get("team", {}).get("name"),
            "Outcome": event.get("pass", {}).get("outcome", {}).get("name")
        })

df = pd.DataFrame(passes)

df["Completed"] = df["Outcome"].isna()

summary = df.groupby("Team").agg(
    Total_Passes=("Completed", "count"),
    Completed_Passes=("Completed", "sum")
).reset_index()

summary["Passing_Accuracy"] = (
    summary["Completed_Passes"] / summary["Total_Passes"] * 100
).round(2)

print("\nPASSING ACCURACY ANALYSIS")
print("=========================")
print(summary.to_string(index=False))
summary.to_csv("data/processed/passing_accuracy.csv", index=False)