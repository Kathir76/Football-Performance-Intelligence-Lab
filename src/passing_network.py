
import json
import pandas as pd
from pathlib import Path

# Project paths
BASE_DIR = Path(__file__).resolve().parent.parent

EVENT_FILE = BASE_DIR / "data/raw/statsbomb/data/events/303596.json"
OUTPUT_DIR = BASE_DIR / "data/processed"

OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

# Load match events
with open(EVENT_FILE, "r", encoding="utf-8") as file:
    events = json.load(file)

# Extract completed passes with recipients
passes = []

for event in events:
    if event.get("type", {}).get("name") != "Pass":
        continue

    pass_data = event.get("pass", {})
    recipient = pass_data.get("recipient", {})

    # StatsBomb: missing outcome means completed
    if pass_data.get("outcome") is not None:
        continue

    if not recipient or not recipient.get("name"):
        continue

    player = event.get("player", {})
    team = event.get("team", {})

    if not player or not team:
        continue

    passes.append({
        "Team": team.get("name"),
        "Passer": player.get("name"),
        "Recipient": recipient.get("name")
    })

# Create DataFrame
passing_df = pd.DataFrame(passes)

# Count connections between players
passing_network = (
    passing_df
    .groupby(["Team", "Passer", "Recipient"])
    .size()
    .reset_index(name="Pass_Count")
    .sort_values(
        ["Team", "Pass_Count"],
        ascending=[True, False]
    )
)

# Export results
output_file = OUTPUT_DIR / "passing_network.csv"
passing_network.to_csv(output_file, index=False)

# Display results
print("=" * 60)
print("PASSING NETWORK ANALYSIS")
print("=" * 60)

print("\nTotal Completed Pass Connections:", len(passing_df))

for team in passing_network["Team"].unique():
    print(f"\n{team} - Top Passing Connections")

    team_data = passing_network[
        passing_network["Team"] == team
    ]

    print(team_data.head(10).to_string(index=False))

print("\nPassing network exported successfully!")
print("File:", output_file)
