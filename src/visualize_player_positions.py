
import pandas as pd
import matplotlib.pyplot as plt
from pathlib import Path
from matplotlib.patches import Rectangle, Circle, Arc

# Project paths
BASE_DIR = Path(__file__).resolve().parent.parent

INPUT_FILE = BASE_DIR / "data/processed/player_positions.csv"
OUTPUT_DIR = BASE_DIR / "data/exports"

OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

# Load player positions
df = pd.read_csv(INPUT_FILE)


def draw_pitch(ax):
    """Draw a StatsBomb-sized football pitch (120 x 80)."""

    # Pitch boundary
    ax.add_patch(
        Rectangle((0, 0), 120, 80, fill=False, linewidth=2)
    )

    # Halfway line
    ax.plot([60, 60], [0, 80], color="black")

    # Centre circle
    ax.add_patch(
        Circle((60, 40), 10, fill=False, linewidth=1.5)
    )

    ax.scatter(60, 40, color="black", s=15)

    # Left penalty area
    ax.add_patch(
        Rectangle((0, 18), 18, 44, fill=False)
    )

    # Right penalty area
    ax.add_patch(
        Rectangle((102, 18), 18, 44, fill=False)
    )

    # Left goal area
    ax.add_patch(
        Rectangle((0, 30), 6, 20, fill=False)
    )

    # Right goal area
    ax.add_patch(
        Rectangle((114, 30), 6, 20, fill=False)
    )

    # Penalty spots
    ax.scatter([12, 108], [40, 40], color="black", s=12)

    # Pitch settings
    ax.set_xlim(-2, 122)
    ax.set_ylim(-2, 82)
    ax.set_aspect("equal")
    ax.axis("off")


# Generate separate pitch for each team
for team in df["Team"].unique():

    team_data = df[df["Team"] == team]

    fig, ax = plt.subplots(figsize=(16, 10))

    draw_pitch(ax)

    # Plot player positions
    ax.scatter(
        team_data["Average_X"],
        team_data["Average_Y"],
        s=team_data["Total_Events"] * 8,
        alpha=0.8,
        edgecolors="black"
    )

    # Player labels
    for _, player in team_data.iterrows():

        ax.annotate(
            player["Player"].split()[-1],
            (
                player["Average_X"],
                player["Average_Y"]
            ),
            fontsize=8,
            ha="center",
            va="bottom"
        )

    ax.set_title(
        f"{team} - Average Player Positions",
        fontsize=18,
        fontweight="bold"
    )

    plt.tight_layout()

    # Save visualization
    safe_team_name = team.lower().replace(" ", "_")

    output_file = (
        OUTPUT_DIR / f"{safe_team_name}_player_positions.png"
    )

    plt.savefig(
        output_file,
        dpi=300,
        bbox_inches="tight"
    )

    plt.close()

    print(f"{team} visualization saved: {output_file}")


print("\nPLAYER POSITION VISUALIZATION COMPLETED!")
