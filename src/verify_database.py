import sqlite3

conn = sqlite3.connect("database/football_analytics.db")
cursor = conn.cursor()

tables = [
    "match_summary",
    "event_summary",
    "passing_accuracy"
]

print("Database Record Verification:\n")

for table in tables:
    cursor.execute(f"SELECT COUNT(*) FROM {table}")
    count = cursor.fetchone()[0]
    print(f"{table}: {count} records")

conn.close()