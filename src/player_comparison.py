
import pandas as pd
import matplotlib.pyplot as plt
import numpy as np
from pathlib import Path

# -----------------------------------------
# 1. PROJECT PATHS
# -----------------------------------------

BASE_DIR = Path(__file__).resolve().parent.parent
DATA_DIR = BASE_DIR / "data" / "processed"
EXPORT_DIR = BASE_DIR / "data" / "exports"

EXPORT_DIR.mkdir(parents=True, exist_ok=True)

INPUT_FILE = DATA_DIR / "player_performance_rating.csv"

# -----------------------------------------
# 2. LOAD PLAYER DATA
# -----------------------------------------

df = pd.read_csv(INPUT_FILE)

required_columns = [
    "Team", "Player", "Overall_Rating",
    "Total_Events", "Total_Passes",
    "Passing_Accuracy", "Total_Shots",
    "Shots_On_Target", "Total_xG",
    "Average_xG"
]

missing = [c for c in required_columns if c not in df.columns]

if missing:
    raise ValueError(f"Missing columns: {missing}")

# -----------------------------------------
# 3. SELECT TWO PLAYERS
# -----------------------------------------

print("\n========== AVAILABLE PLAYERS ==========")

for index, row in df.sort_values(
    ["Team", "Player"]
).reset_index(drop=True).iterrows():

    print(
        f"{index + 1}. {row['Player']} "
        f"({row['Team']})"
    )

print("\nEnter the exact player names shown above.")

player1_name = input("\nEnter Player 1: ").strip()
player2_name = input("Enter Player 2: ").strip()

if player1_name == player2_name:
    raise ValueError("Please select two different players.")

matches1 = df[df["Player"].str.casefold() == player1_name.casefold()]
matches2 = df[df["Player"].str.casefold() == player2_name.casefold()]

if len(matches1) != 1 or len(matches2) != 1:
    raise ValueError(
        "Player not found or name is ambiguous. "
        "Enter the exact player name from the list."
    )

player1 = matches1.iloc[0]
player2 = matches2.iloc[0]

# -----------------------------------------
# 4. DEFINE COMPARISON METRICS
# -----------------------------------------

metrics = {
    "Overall Rating": "Overall_Rating",
    "Total Events": "Total_Events",
    "Total Passes": "Total_Passes",
    "Passing Accuracy (%)": "Passing_Accuracy",
    "Total Shots": "Total_Shots",
    "Shots On Target": "Shots_On_Target",
    "Total xG": "Total_xG",
    "Average xG": "Average_xG"
}

comparison = []

for label, column in metrics.items():

    value1 = float(player1[column])
    value2 = float(player2[column])

    comparison.append({
        "Metric": label,
        player1["Player"]: round(value1, 3),
        player2["Player"]: round(value2, 3),
        "Difference (P1 - P2)": round(value1 - value2, 3)
    })

comparison_df = pd.DataFrame(comparison)

# -----------------------------------------
# 5. DISPLAY COMPARISON
# -----------------------------------------

print("\n========== PLAYER COMPARISON ==========")

print(
    f"\nPlayer 1: {player1['Player']} "
    f"({player1['Team']})"
)

print(
    f"Player 2: {player2['Player']} "
    f"({player2['Team']})"
)

print("\n", comparison_df.to_string(index=False))

# -----------------------------------------
# 6. RADAR CHART
# -----------------------------------------

radar_metrics = [
    "Total_Events_Score",
    "Total_Passes_Score",
    "Passing_Accuracy_Score",
    "Shots_On_Target_Score",
    "Total_xG_Score"
]

labels = [
    "Event Involvement",
    "Pass Volume",
    "Passing Accuracy",
    "Shots on Target",
    "Expected Goals"
]

values1 = [float(player1[m]) for m in radar_metrics]
values2 = [float(player2[m]) for m in radar_metrics]

angles = np.linspace(
    0, 2 * np.pi, len(labels), endpoint=False
).tolist()

angles += angles[:1]
values1 += values1[:1]
values2 += values2[:1]

fig, ax = plt.subplots(
    figsize=(8, 8),
    subplot_kw={"polar": True}
)

ax.plot(
    angles, values1,
    linewidth=2,
    label=player1["Player"]
)

ax.fill(angles, values1, alpha=0.15)

ax.plot(
    angles, values2,
    linewidth=2,
    label=player2["Player"]
)

ax.fill(angles, values2, alpha=0.15)

ax.set_xticks(angles[:-1])
ax.set_xticklabels(labels)

ax.set_ylim(0, 100)
ax.set_title(
    "Player Performance Comparison",
    pad=25
)

ax.legend(
    loc="upper right",
    bbox_to_anchor=(1.35, 1.15)
)

plt.tight_layout()

chart_path = EXPORT_DIR / "player_comparison_radar.png"

plt.savefig(
    chart_path,
    dpi=300,
    bbox_inches="tight"
)

plt.close()

# -----------------------------------------
# 7. EXPORT COMPARISON
# -----------------------------------------

csv_path = DATA_DIR / "player_comparison.csv"

comparison_df.to_csv(
    csv_path,
    index=False
)

# -----------------------------------------
# 8. SUMMARY
# -----------------------------------------

print("\n========== COMPARISON SUMMARY ==========")

rating_difference = (
    float(player1["Overall_Rating"])
    - float(player2["Overall_Rating"])
)

if rating_difference > 0:
    print(f"{player1['Player']} has the higher overall rating.")

elif rating_difference < 0:
    print(f"{player2['Player']} has the higher overall rating.")

else:
    print("Both players have equal overall ratings.")

print("\n========== EXPORT STATUS ==========")
print("CSV:", csv_path)
print("Radar Chart:", chart_path)

print("\nPhase 6.3 Player Comparison Completed!")
