
import json
import pandas as pd
from pathlib import Path

EVENTS_FILE = Path("data/raw/statsbomb/data/events/303596.json")
OUTPUT_FILE = Path("data/processed/ball_progression.csv")
TEAM_OUTPUT = Path("data/processed/team_ball_progression.csv")

with open(EVENTS_FILE, "r", encoding="utf-8") as file:
    events = json.load(file)

progression_data = []

for event in events:
    event_type = event.get("type", {}).get("name")

    if event_type not in ["Pass", "Carry"]:
        continue

    team = event.get("team", {}).get("name")
    player = event.get("player", {}).get("name")
    period = event.get("period")
    start = event.get("location")

    action_data = event.get(event_type.lower(), {})
    end = action_data.get("end_location")

    if not team or not player or not start or not end:
        continue

    start_x = start[0]
    end_x = end[0]

    # Positive X-coordinate movement
    forward_distance = end_x - start_x

    if forward_distance > 0:
        progression_data.append({
            "Team": team,
            "Player": player,
            "Period": period,
            "Action": event_type,
            "Start_X": start_x,
            "End_X": end_x,
            "Forward_Distance": round(forward_distance, 2)
        })

df = pd.DataFrame(progression_data)

OUTPUT_FILE.parent.mkdir(parents=True, exist_ok=True)

if df.empty:
    print("No forward movement actions found.")

else:
    player_summary = (
        df.groupby(["Team", "Player", "Action"])
        .agg(
            Progression_Actions=("Action", "count"),
            Total_Forward_Distance=("Forward_Distance", "sum"),
            Average_Forward_Distance=("Forward_Distance", "mean")
        )
        .reset_index()
        .sort_values("Total_Forward_Distance", ascending=False)
    )

    team_summary = (
        df.groupby(["Team", "Action"])
        .agg(
            Total_Actions=("Action", "count"),
            Total_Forward_Distance=("Forward_Distance", "sum")
        )
        .reset_index()
    )

    player_summary.to_csv(OUTPUT_FILE, index=False)
    team_summary.to_csv(TEAM_OUTPUT, index=False)

    print("=" * 65)
    print("RAW X-AXIS BALL PROGRESSION ANALYSIS")
    print("=" * 65)

    print("\nPLAYER PERFORMANCE")
    print(player_summary.to_string(index=False))

    print("\nTEAM PERFORMANCE")
    print(team_summary.to_string(index=False))

    print("\nTotal Forward Movement Actions:", len(df))
    print("\nPlayer report:", OUTPUT_FILE)
    print("Team report:", TEAM_OUTPUT)

    print("\nAnalysis exported successfully!")
    print("NOTE: This measures positive X-coordinate movement,")
    print("not an official progressive-pass or carry classification.")
