import sqlite3

# Connect to SQLite database
conn = sqlite3.connect("database/football_analytics.db")

# Create cursor
cursor = conn.cursor()

# Read SQL file
with open("sql/create_tables.sql", "r") as file:
    sql_script = file.read()

# Execute SQL commands
cursor.executescript(sql_script)

# Save changes
conn.commit()

# Close connection
conn.close()

print("All database tables created successfully!")