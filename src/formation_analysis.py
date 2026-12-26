
import json
import pandas as pd
from pathlib import Path

# Project paths
BASE_DIR = Path(__file__).resolve().parent.parent

LINEUP_FILE = BASE_DIR / "data/raw/statsbomb/data/lineups/303596.json"
OUTPUT_DIR = BASE_DIR / "data/processed"

OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

# Load lineup data
with open(LINEUP_FILE, "r", encoding="utf-8") as file:
    lineups = json.load(file)

formation_data = []
team_formations = {
    "Barcelona": "4-3-3",
    "Real Madrid": "4-1-2-1-2"
}

for team_data in lineups:

    team_name = team_data.get("team_name")
    players = team_data.get("lineup", [])

    for player in players:
        positions = player.get("positions", [])

        if not positions or positions[0].get("start_reason") != "Starting XI":
            continue

        starting_position = positions[0]

        formation_data.append({
            "Team": team_name,
            "Formation": team_formations.get(team_name),
            "Player": player.get("player_name"),
            "Jersey_Number": player.get("jersey_number"),
            "Position": starting_position.get("position"),
            "Position_Name": starting_position.get("position"),
            "Start_Reason": starting_position.get("start_reason"),
            "End_Reason": starting_position.get("end_reason")
        })

# Create DataFrame
formation_df = pd.DataFrame(formation_data)

# Export formation dataset
output_file = OUTPUT_DIR / "team_formation.csv"

formation_df.to_csv(output_file, index=False)

# Display results
print("=" * 60)
print("TEAM FORMATION ANALYSIS")
print("=" * 60)

for team in formation_df["Team"].unique():

    team_data = formation_df[
        formation_df["Team"] == team
    ]

    print(f"\n{team}")
    print("-" * 40)

    print("Players with lineup position data:", len(team_data))

    print(
        team_data[
            ["Player", "Jersey_Number", "Position_Name"]
        ].to_string(index=False)
    )

print("\nFormation data exported successfully!")
print("File:", output_file)
