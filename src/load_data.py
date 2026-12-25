
import sqlite3
import pandas as pd

# Connect to SQLite database
conn = sqlite3.connect("database/football_analytics.db")

# Load CSV datasets
match_data = pd.read_csv("data/processed/match_summary.csv")
event_data = pd.read_csv("data/processed/event_summary.csv")
passing_data = pd.read_csv("data/processed/passing_accuracy.csv")

# Import data into SQLite tables
match_data.to_sql("match_summary", conn, if_exists="replace", index=False)
event_data.to_sql("event_summary", conn, if_exists="replace", index=False)
passing_data.to_sql("passing_accuracy", conn, if_exists="replace", index=False)

# Close database connection
conn.close()

print("All CSV datasets imported successfully!")
