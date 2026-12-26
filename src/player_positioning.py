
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

position_data = []

for event in events:

    player = event.get("player")
    team = event.get("team")
    location = event.get("location")

    if not player or not team or not location:
        continue

    if len(location) < 2:
        continue

    position_data.append({
        "Team": team.get("name"),
        "Player": player.get("name"),
        "X": location[0],
        "Y": location[1],
        "Event_Type": event.get("type", {}).get("name")
    })

# Create DataFrame
df = pd.DataFrame(position_data)

# Calculate average player positions
average_positions = (
    df.groupby(["Team", "Player"])
    .agg(
        Average_X=("X", "mean"),
        Average_Y=("Y", "mean"),
        Total_Events=("Event_Type", "count")
    )
    .reset_index()
)

# Sort by team and event count
average_positions = average_positions.sort_values(
    ["Team", "Total_Events"],
    ascending=[True, False]
)

# Export results
output_file = OUTPUT_DIR / "player_positions.csv"

average_positions.to_csv(output_file, index=False)

# Display results
print("=" * 60)
print("PLAYER POSITIONING ANALYSIS")
print("=" * 60)

print("\nTotal Player Events:", len(df))
print("Total Players:", average_positions["Player"].nunique())

for team in average_positions["Team"].unique():

    print(f"\n{team} - Average Player Positions")

    team_data = average_positions[
        average_positions["Team"] == team
    ]

    print(team_data.head(10).round(2).to_string(index=False))

print("\nPlayer positioning analysis completed!")
print("Exported:", output_file)
