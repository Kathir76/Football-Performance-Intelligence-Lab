
import json
import pandas as pd
from pathlib import Path

# -----------------------------------------
# 1. PROJECT PATHS
# -----------------------------------------

BASE_DIR = Path(__file__).resolve().parent.parent

EVENT_FILE = BASE_DIR / "data/raw/statsbomb/data/events/303596.json"
OUTPUT_DIR = BASE_DIR / "data/processed"

OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

# -----------------------------------------
# 2. LOAD MATCH EVENTS
# -----------------------------------------

with open(EVENT_FILE, "r", encoding="utf-8") as file:
    events = json.load(file)

shots = []

# -----------------------------------------
# 3. EXTRACT SHOT INFORMATION
# -----------------------------------------

for event in events:

    if event.get("type", {}).get("name") != "Shot":
        continue

    shot = event.get("shot", {})
    player = event.get("player", {})
    team = event.get("team", {})

    xg = shot.get("statsbomb_xg")

    if xg is None:
        continue

    location = event.get("location", [None, None])

    shots.append({
        "Team": team.get("name"),
        "Player": player.get("name"),
        "Minute": event.get("minute"),
        "Period": event.get("period"),
        "X": location[0] if len(location) > 0 else None,
        "Y": location[1] if len(location) > 1 else None,
        "xG": float(xg),
        "Shot_Type": shot.get("type", {}).get("name"),
        "Body_Part": shot.get("body_part", {}).get("name"),
        "Outcome": shot.get("outcome", {}).get("name")
    })

# -----------------------------------------
# 4. CREATE SHOT DATAFRAME
# -----------------------------------------

df = pd.DataFrame(shots)

if df.empty:
    raise ValueError("No shot data found.")

df["Goal"] = (df["Outcome"] == "Goal").astype(int)

# -----------------------------------------
# 5. TEAM xG ANALYSIS
# -----------------------------------------

team_xg = (
    df.groupby("Team")
    .agg(
        Total_Shots=("xG", "count"),
        Total_xG=("xG", "sum"),
        Average_xG=("xG", "mean"),
        Goals=("Goal", "sum")
    )
    .reset_index()
)

team_xg["Total_xG"] = team_xg["Total_xG"].round(3)
team_xg["Average_xG"] = team_xg["Average_xG"].round(3)

team_xg["Shot_Conversion_Rate"] = (
    team_xg["Goals"] / team_xg["Total_Shots"] * 100
).round(2)

team_xg["Goals_minus_xG"] = (
    team_xg["Goals"] - team_xg["Total_xG"]
).round(3)

# -----------------------------------------
# 6. PLAYER xG ANALYSIS
# -----------------------------------------

player_xg = (
    df.groupby(["Team", "Player"])
    .agg(
        Total_Shots=("xG", "count"),
        Total_xG=("xG", "sum"),
        Average_xG=("xG", "mean"),
        Goals=("Goal", "sum")
    )
    .reset_index()
)

player_xg["Total_xG"] = player_xg["Total_xG"].round(3)
player_xg["Average_xG"] = player_xg["Average_xG"].round(3)

player_xg["Goals_minus_xG"] = (
    player_xg["Goals"] - player_xg["Total_xG"]
).round(3)

player_xg = player_xg.sort_values(
    "Total_xG", ascending=False
)

# -----------------------------------------
# 7. SHOT QUALITY CATEGORIES
# -----------------------------------------

def classify_shot_quality(xg):

    if xg >= 0.30:
        return "High Quality"

    elif xg >= 0.10:
        return "Medium Quality"

    return "Low Quality"


df["Shot_Quality"] = df["xG"].apply(
    classify_shot_quality
)

shot_quality = (
    df.groupby(["Team", "Shot_Quality"])
    .size()
    .reset_index(name="Shot_Count")
)

# -----------------------------------------
# 8. EXPORT DATASETS
# -----------------------------------------

df.to_csv(
    OUTPUT_DIR / "shot_xg_details.csv",
    index=False
)

team_xg.to_csv(
    OUTPUT_DIR / "team_xg_analysis.csv",
    index=False
)

player_xg.to_csv(
    OUTPUT_DIR / "player_xg_analysis.csv",
    index=False
)

shot_quality.to_csv(
    OUTPUT_DIR / "shot_quality_analysis.csv",
    index=False
)

# -----------------------------------------
# 9. DISPLAY RESULTS
# -----------------------------------------

print("\n========== SHOT xG ANALYSIS ==========")

print("\nTotal Shots:", len(df))
print("Total Match xG:", round(df["xG"].sum(), 3))
print("Total Goals:", int(df["Goal"].sum()))

print("\n========== TEAM xG ANALYSIS ==========")
print(team_xg.to_string(index=False))

print("\n========== TOP 10 PLAYERS BY xG ==========")
print(player_xg.head(10).to_string(index=False))

print("\n========== SHOT QUALITY ANALYSIS ==========")
print(shot_quality.to_string(index=False))

print("\n========== EXPORT STATUS ==========")
print("shot_xg_details.csv")
print("team_xg_analysis.csv")
print("player_xg_analysis.csv")
print("shot_quality_analysis.csv")

print("\nPhase 6.1 xG analysis completed successfully!")
