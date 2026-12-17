import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("data/processed/match_summary.csv")

ax = df.plot(
    x="Team",
    y=["Passes", "Shots"],
    kind="bar",
    figsize=(10, 6)
)

for container in ax.containers:
    ax.bar_label(container, padding=3)

plt.title("Barcelona vs Real Madrid - Match Performance")
plt.xlabel("Team")
plt.ylabel("Count")
plt.xticks(rotation=0)
plt.legend(title="Metrics")
plt.tight_layout()

plt.savefig(
    "data/exports/match_performance.png",
    dpi=300
)

plt.show()

print("Professional chart saved successfully!")