import sqlite3
import pandas as pd

# Connect to SQLite database
conn = sqlite3.connect("database/football_analytics.db")

# Retrieve football match data
query = """
SELECT
    m.Team,
    m.Passes,
    m.Shots,
    p.Passing_Accuracy
FROM match_summary AS m
INNER JOIN passing_accuracy AS p
ON m.Team = p.Team;
"""

match_data = pd.read_sql_query(query, conn)

# Display results
print("\nFOOTBALL PERFORMANCE INTELLIGENCE LAB")
print("=" * 50)

print("\nMATCH SUMMARY:")
print(match_data)
# Export SQL results to CSV
match_data.to_csv(
    "data/processed/sql_team_performance.csv",
    index=False
)

print("\nSQL analysis exported successfully!")
# Team Performance Comparison
print("\nTEAM PERFORMANCE COMPARISON")
print("=" * 50)

top_passes = match_data.loc[match_data["Passes"].idxmax()]
top_shots = match_data.loc[match_data["Shots"].idxmax()]
top_accuracy = match_data.loc[
    match_data["Passing_Accuracy"].idxmax()
]

print(f"Most Passes: {top_passes['Team']} ({top_passes['Passes']})")
print(f"Most Shots: {top_shots['Team']} ({top_shots['Shots']})")
print(
    f"Highest Passing Accuracy: "
    f"{top_accuracy['Team']} ({top_accuracy['Passing_Accuracy']}%)"
)
# Passing Accuracy Difference
accuracy_difference = abs(
    top_accuracy["Passing_Accuracy"]
    - match_data.loc[
        match_data["Team"] != top_accuracy["Team"],
        "Passing_Accuracy"
    ].iloc[0]
)

print(
    f"\nPassing Accuracy Difference: "
    f"{accuracy_difference:.2f}%"
)

# Close database connection
conn.close()

print("\nDatabase connection successful!")