
import pandas as pd
from pathlib import Path

# -----------------------------------------
# 1. PROJECT PATHS
# -----------------------------------------

BASE_DIR = Path(__file__).resolve().parent.parent

DATA_DIR = BASE_DIR / "data" / "processed"

PLAYER_FILE = DATA_DIR / "player_performance.csv"
XG_FILE = DATA_DIR / "player_xg_analysis.csv"

OUTPUT_FILE = DATA_DIR / "player_performance_rating.csv"

# -----------------------------------------
# 2. LOAD DATASETS
# -----------------------------------------

players = pd.read_csv(PLAYER_FILE)
player_xg = pd.read_csv(XG_FILE)

# Standardize column names for merging
players = players.rename(columns={
    "team.name": "Team",
    "player.name": "Player"
})

# -----------------------------------------
# 3. MERGE xG DATA
# -----------------------------------------

xg_columns = [
    "Team",
    "Player",
    "Average_xG"
]

df = players.merge(
    player_xg[xg_columns],
    on=["Team", "Player"],
    how="left",
    validate="one_to_one"
)

df["Average_xG"] = df["Average_xG"].fillna(0)

# -----------------------------------------
# 4. CHECK REQUIRED METRICS
# -----------------------------------------

required_columns = [
    "Team",
    "Player",
    "Total_Events",
    "Total_Passes",
    "Passing_Accuracy",
    "Total_xG",
    "Shots_On_Target"
]

missing = [
    col for col in required_columns
    if col not in df.columns
]

if missing:
    raise ValueError(
        f"Missing required columns: {missing}"
    )

if df["Player"].duplicated().any():
    raise ValueError(
        "Duplicate player names found. "
        "Check the player dataset."
    )

# -----------------------------------------
# 5. DEFINE PERFORMANCE WEIGHTS
# -----------------------------------------

weights = {
    "Total_xG": 0.30,
    "Passing_Accuracy": 0.25,
    "Shots_On_Target": 0.15,
    "Total_Passes": 0.15,
    "Total_Events": 0.15
}

# -----------------------------------------
# 6. CALCULATE COMPONENT SCORES
# -----------------------------------------

for metric, weight in weights.items():

    component_name = metric + "_Score"

    df[component_name] = (
        df[metric]
        .fillna(0)
        .rank(method="average", pct=True)
        * 100
    )

# -----------------------------------------
# 7. CALCULATE OVERALL RATING
# -----------------------------------------

df["Overall_Rating"] = 0

for metric, weight in weights.items():

    component_name = metric + "_Score"

    df["Overall_Rating"] += (
        df[component_name] * weight
    )

df["Overall_Rating"] = (
    df["Overall_Rating"].round(2)
)

# -----------------------------------------
# 8. PERFORMANCE CLASSIFICATION
# -----------------------------------------

def classify_performance(rating):

    if rating >= 80:
        return "Excellent"

    elif rating >= 60:
        return "Very Good"

    elif rating >= 40:
        return "Good"

    elif rating >= 20:
        return "Average"

    return "Developing"


df["Performance_Level"] = (
    df["Overall_Rating"].apply(
        classify_performance
    )
)

# -----------------------------------------
# 9. RANK PLAYERS
# -----------------------------------------

df = df.sort_values(
    "Overall_Rating",
    ascending=False
).reset_index(drop=True)

df["Overall_Rank"] = (
    df["Overall_Rating"]
    .rank(method="min", ascending=False)
    .astype(int)
)

# -----------------------------------------
# 10. SELECT OUTPUT COLUMNS
# -----------------------------------------

output_columns = [
    "Overall_Rank",
    "Team",
    "Player",
    "Overall_Rating",
    "Performance_Level",
    "Total_Events",
    "Total_Passes",
    "Passing_Accuracy",
    "Total_Shots",
    "Shots_On_Target",
    "Total_xG",
    "Average_xG",
    "Total_xG_Score",
    "Passing_Accuracy_Score",
    "Shots_On_Target_Score",
    "Total_Passes_Score",
    "Total_Events_Score"
]

output_columns = [
    col for col in output_columns
    if col in df.columns
]

result = df[output_columns]

# -----------------------------------------
# 11. EXPORT RESULTS
# -----------------------------------------

result.to_csv(
    OUTPUT_FILE,
    index=False
)

# -----------------------------------------
# 12. DISPLAY RESULTS
# -----------------------------------------

print("\n========== PLAYER PERFORMANCE RATINGS ==========")

print(
    result[
        [
            "Overall_Rank",
            "Player",
            "Team",
            "Overall_Rating",
            "Performance_Level"
        ]
    ].to_string(index=False)
)

print("\n========== TOP 5 PLAYERS ==========")

print(
    result.head(5)[
        [
            "Player",
            "Team",
            "Overall_Rating",
            "Performance_Level"
        ]
    ].to_string(index=False)
)

print("\n========== TEAM RATING SUMMARY ==========")

team_summary = (
    result.groupby("Team")
    .agg(
        Players=("Player", "count"),
        Average_Rating=("Overall_Rating", "mean"),
        Highest_Rating=("Overall_Rating", "max")
    )
    .round(2)
)

print(team_summary)

print("\nExported:", OUTPUT_FILE)
print("Total Players Evaluated:", len(result))
print("Phase 6.2 completed successfully!")
