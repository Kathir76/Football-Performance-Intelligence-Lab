
import json
import pandas as pd
from pathlib import Path

# ==========================================
# 1. LOAD STATSBOMB MATCH DATA
# ==========================================

file_path = "data/raw/statsbomb/data/events/303596.json"

with open(file_path, "r", encoding="utf-8") as file:
    events = json.load(file)

df = pd.json_normalize(events)

print("\nFOOTBALL PLAYER PERFORMANCE ANALYSIS")
print("=" * 60)

print("Total Events:", len(df))
print("Total Columns:", len(df.columns))


# ==========================================
# 2. PLAYER EVENT ANALYSIS
# ==========================================

player_events = df.dropna(subset=["player.name"])

player_summary = (
    player_events
    .groupby(["team.name", "player.name"])
    .agg(
        Total_Events=("id", "count")
    )
    .reset_index()
)

player_summary = player_summary.sort_values(
    by="Total_Events",
    ascending=False
)

print("\nPLAYER EVENT SUMMARY")
print("=" * 70)
print(player_summary.to_string(index=False))


# ==========================================
# 3. PLAYER PASSING ANALYSIS
# ==========================================

pass_events = df[df["type.name"] == "Pass"].copy()

player_passing = (
    pass_events
    .groupby(["team.name", "player.name"])
    .agg(
        Total_Passes=("id", "count"),
        Completed_Passes=(
            "pass.outcome.name",
            lambda x: x.isna().sum()
        )
    )
    .reset_index()
)

player_passing["Passing_Accuracy"] = (
    player_passing["Completed_Passes"]
    / player_passing["Total_Passes"] * 100
).round(2)

player_passing = player_passing.sort_values(
    by="Passing_Accuracy",
    ascending=False
)

print("\nPLAYER PASSING PERFORMANCE")
print("=" * 70)
print(player_passing.to_string(index=False))


# ==========================================
# 4. PLAYER SHOOTING ANALYSIS
# ==========================================

shot_events = df[df["type.name"] == "Shot"].copy()

player_shooting = (
    shot_events
    .groupby(["team.name", "player.name"])
    .agg(
        Total_Shots=("id", "count"),
        Goals=(
            "shot.outcome.name",
            lambda x: (x == "Goal").sum()
        ),
        Total_xG=("shot.statsbomb_xg", "sum")
    )
    .reset_index()
)

player_shooting["Total_xG"] = (
    player_shooting["Total_xG"].round(3)
)

player_shooting = player_shooting.sort_values(
    by="Total_Shots",
    ascending=False
)

print("\nPLAYER SHOOTING PERFORMANCE")
print("=" * 70)
print(player_shooting.to_string(index=False))


# ==========================================
# 5. PLAYER SHOT ACCURACY
# ==========================================

shot_events["Shot_On_Target"] = (
    shot_events["shot.outcome.name"].isin(
        ["Goal", "Saved", "Saved to Post"]
    )
)

shot_accuracy = (
    shot_events
    .groupby(["team.name", "player.name"])
    .agg(
        Total_Shots=("id", "count"),
        Shots_On_Target=("Shot_On_Target", "sum")
    )
    .reset_index()
)

shot_accuracy["Shot_Accuracy"] = (
    shot_accuracy["Shots_On_Target"]
    / shot_accuracy["Total_Shots"] * 100
).round(2)

print("\nPLAYER SHOT ACCURACY")
print("=" * 70)
print(shot_accuracy.to_string(index=False))


# ==========================================
# 6. SHOT OUTCOME DISTRIBUTION
# ==========================================

print("\nSHOT OUTCOME DISTRIBUTION")
print("=" * 50)

print(
    shot_events["shot.outcome.name"]
    .value_counts(dropna=False)
)


# ==========================================
# 7. COMBINE PLAYER PERFORMANCE DATA
# ==========================================

player_performance = (
    player_summary
    .merge(
        player_passing,
        on=["team.name", "player.name"],
        how="left"
    )
    .merge(
        player_shooting,
        on=["team.name", "player.name"],
        how="left"
    )
    .merge(
        shot_accuracy[
            [
                "team.name",
                "player.name",
                "Shots_On_Target",
                "Shot_Accuracy"
            ]
        ],
        on=["team.name", "player.name"],
        how="left"
    )
)

# Fill missing statistics for players without shots
player_performance[
    [
        "Total_Shots",
        "Goals",
        "Total_xG",
        "Shots_On_Target",
        "Shot_Accuracy"
    ]
] = player_performance[
    [
        "Total_Shots",
        "Goals",
        "Total_xG",
        "Shots_On_Target",
        "Shot_Accuracy"
    ]
].fillna(0)

# Fill missing passing statistics if applicable
player_performance[
    ["Total_Passes", "Completed_Passes", "Passing_Accuracy"]
] = player_performance[
    ["Total_Passes", "Completed_Passes", "Passing_Accuracy"]
].fillna(0)


# ==========================================
# 8. PLAYER PERFORMANCE RANKINGS
# ==========================================

ranking_metrics = [
    "Total_Events",
    "Passing_Accuracy",
    "Total_Shots",
    "Total_xG"
]

for metric in ranking_metrics:

    player_performance[f"{metric}_Rank"] = (
        player_performance
        .groupby("team.name")[metric]
        .rank(
            method="min",
            ascending=False
        )
        .astype(int)
    )


# ==========================================
# 9. SEPARATE TEAM LEADERBOARDS
# ==========================================

for team in ["Barcelona", "Real Madrid"]:

    print(f"\n{team.upper()} PLAYER PERFORMANCE RANKING")
    print("=" * 100)

    team_data = player_performance[
        player_performance["team.name"] == team
    ].sort_values(
        by=[
            "Total_Events",
            "Passing_Accuracy",
            "Total_Shots"
        ],
        ascending=[False, False, False]
    )

    print(
        team_data[
            [
                "player.name",
                "Total_Events",
                "Total_Passes",
                "Passing_Accuracy",
                "Total_Shots",
                "Shots_On_Target",
                "Shot_Accuracy",
                "Goals",
                "Total_xG",
                "Total_xG_Rank"
            ]
        ].to_string(index=False)
    )


# ==========================================
# 10. EXPORT PLAYER PERFORMANCE DATASET
# ==========================================

output_path = Path("data/processed")
output_path.mkdir(parents=True, exist_ok=True)

csv_path = output_path / "player_performance.csv"

player_performance.to_csv(
    csv_path,
    index=False
)

print("\n" + "=" * 70)
print("PLAYER PERFORMANCE ANALYSIS COMPLETED")
print("=" * 70)

print("Total Players:", len(player_performance))
print("Total Shots:", int(player_performance["Total_Shots"].sum()))
print("Total Goals:", int(player_performance["Goals"].sum()))

print("\nPlayer performance dataset exported successfully!")
print("File:", csv_path)
