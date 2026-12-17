import json
import pandas as pd
import matplotlib.pyplot as plt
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
            "Outcome": event.get("shot", {}).get("outcome", {}).get("name")
        })

df = pd.DataFrame(shots)

shot_summary = pd.crosstab(df["Team"], df["Outcome"])

ax = shot_summary.plot(
    kind="bar",
    stacked=True,
    figsize=(10, 6)
)

plt.title("Shot Outcomes - Barcelona vs Real Madrid")
plt.xlabel("Team")
plt.ylabel("Number of Shots")
plt.xticks(rotation=0)
plt.legend(title="Shot Outcome")
plt.tight_layout()

plt.savefig(
    "data/exports/shot_outcomes.png",
    dpi=300
)

plt.show()

print("\nShot outcome chart saved successfully!")
print(shot_summary)