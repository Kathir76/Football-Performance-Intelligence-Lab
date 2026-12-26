
import pandas as pd
import matplotlib.pyplot as plt
from pathlib import Path

# --------------------------------------------------
# FILE PATHS
# --------------------------------------------------

DATA_DIR = Path("data/processed")
EXPORT_DIR = Path("data/exports")

POSSESSION_FILE = DATA_DIR / "possession_analysis.csv"
PROGRESSION_FILE = DATA_DIR / "ball_progression.csv"

EXPORT_DIR.mkdir(parents=True, exist_ok=True)

# --------------------------------------------------
# LOAD DATA
# --------------------------------------------------

possession = pd.read_csv(POSSESSION_FILE)
progression = pd.read_csv(PROGRESSION_FILE)

# --------------------------------------------------
# VISUALIZATION 1: POSSESSION COMPARISON
# --------------------------------------------------

plt.figure(figsize=(9, 6))

plt.bar(
    possession["Team"],
    possession["Estimated_Possession_Percentage"]
)

plt.title("Estimated Team Possession Share")
plt.xlabel("Team")
plt.ylabel("Estimated Possession Share (%)")
plt.ylim(0, 100)

for index, value in enumerate(
    possession["Estimated_Possession_Percentage"]
):
    plt.text(index, value + 1, f"{value:.2f}%", ha="center")

plt.tight_layout()

plt.savefig(
    EXPORT_DIR / "team_possession_comparison.png",
    dpi=300
)

plt.close()

# --------------------------------------------------
# VISUALIZATION 2: PLAYER BALL MOVEMENT
# --------------------------------------------------

top_players = (
    progression.groupby(["Team", "Player"])
    ["Total_Forward_Distance"]
    .sum()
    .reset_index()
)

top_players = top_players.sort_values(
    "Total_Forward_Distance",
    ascending=False
).head(10)

top_players = top_players.sort_values(
    "Total_Forward_Distance"
)

plt.figure(figsize=(12, 7))

plt.barh(
    top_players["Player"],
    top_players["Total_Forward_Distance"]
)

plt.title("Top 10 Players - Positive X-Axis Movement")
plt.xlabel("Total Positive X-Axis Movement (Pitch Units)")
plt.ylabel("Player")

plt.tight_layout()

plt.savefig(
    EXPORT_DIR / "top_player_ball_movement.png",
    dpi=300
)

plt.close()

# --------------------------------------------------
# DISPLAY RESULTS
# --------------------------------------------------

print("=" * 65)
print("TACTICAL VISUALIZATIONS GENERATED")
print("=" * 65)

print("\nGenerated Files:")

print(EXPORT_DIR / "team_possession_comparison.png")
print(EXPORT_DIR / "top_player_ball_movement.png")

print("\nVisualization generation completed successfully!")

print("\nNOTE: Possession values are sequence-based estimates.")
print("Ball movement measures positive X-coordinate displacement.")
