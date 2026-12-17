import json
import pandas as pd
import matplotlib.pyplot as plt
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

summary["Accuracy"] = (
    summary["Completed_Passes"] /
    summary["Total_Passes"] * 100
)

ax = summary.plot(
    x="Team",
    y="Accuracy",
    kind="bar",
    figsize=(9, 5),
    legend=False
)

ax.bar_label(ax.containers[0], fmt="%.2f%%", padding=3)

plt.title("Passing Accuracy - Barcelona vs Real Madrid")
plt.xlabel("Team")
plt.ylabel("Passing Accuracy (%)")
plt.ylim(0, 100)
plt.xticks(rotation=0)
plt.tight_layout()

plt.savefig(
    "data/exports/passing_accuracy.png",
    dpi=300
)

plt.show()

print("\nPassing accuracy chart saved successfully!")