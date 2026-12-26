
import pandas as pd
import networkx as nx
import matplotlib.pyplot as plt
from pathlib import Path

# Project paths
BASE_DIR = Path(__file__).resolve().parent.parent

INPUT_FILE = BASE_DIR / "data/processed/passing_network.csv"
OUTPUT_DIR = BASE_DIR / "data/exports"

OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

# Load passing network data
df = pd.read_csv(INPUT_FILE)

# Generate one graph for each team
for team in df["Team"].unique():

    team_data = df[df["Team"] == team].copy()

    # Create directed graph
    G = nx.DiGraph()

    for _, row in team_data.iterrows():
        G.add_edge(
            row["Passer"],
            row["Recipient"],
            weight=row["Pass_Count"]
        )

    # Calculate player connectivity
    centrality = nx.degree_centrality(G)

    # Layout
    positions = nx.spring_layout(
        G,
        seed=42,
        k=1.5
    )

    # Node sizes based on connectivity
    node_sizes = [
        1000 + centrality[node] * 5000
        for node in G.nodes()
    ]

    # Edge widths based on pass frequency
    edge_widths = [
        G[u][v]["weight"] * 0.35
        for u, v in G.edges()
    ]

    plt.figure(figsize=(16, 12))

    nx.draw_networkx_nodes(
        G,
        positions,
        node_size=node_sizes,
        node_color="skyblue",
        edgecolors="black"
    )

    nx.draw_networkx_edges(
        G,
        positions,
        width=edge_widths,
        edge_color="gray",
        arrows=True,
        arrowsize=15,
        connectionstyle="arc3,rad=0.08"
    )

    nx.draw_networkx_labels(
        G,
        positions,
        font_size=8,
        font_weight="bold"
    )

    plt.title(
        f"{team} - Passing Network",
        fontsize=18,
        fontweight="bold"
    )

    plt.axis("off")
    plt.tight_layout()

    # Save graph
    safe_team_name = team.lower().replace(" ", "_")

    output_file = (
        OUTPUT_DIR / f"{safe_team_name}_passing_network.png"
    )

    plt.savefig(
        output_file,
        dpi=300,
        bbox_inches="tight"
    )

    plt.close()

    print(f"{team} graph saved: {output_file}")

print("\nPASSING NETWORK VISUALIZATION COMPLETED!")
