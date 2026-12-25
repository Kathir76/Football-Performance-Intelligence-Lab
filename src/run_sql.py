
import sqlite3

# Connect to SQLite database
conn = sqlite3.connect("database/football_analytics.db")
cursor = conn.cursor()

# Read SQL file
with open("sql/basic_queries.sql", "r") as file:
    sql_script = file.read()

# Split SQL script into individual statements
statements = []
current_statement = ""

for line in sql_script.splitlines():
    current_statement += line + "\n"

    if sqlite3.complete_statement(current_statement):
        if current_statement.strip():
            statements.append(current_statement.strip())
        current_statement = ""

# Execute and display each query
print("\nFOOTBALL PERFORMANCE INTELLIGENCE LAB")
print("=" * 60)

try:
    for number, statement in enumerate(statements, start=1):

        # Skip empty statements
        if not statement.strip():
            continue

        print(f"\nQUERY {number}")
        print("-" * 60)

        cursor.execute(statement)

        # Display SELECT query results
        if cursor.description:
            columns = [column[0] for column in cursor.description]
            rows = cursor.fetchall()

            print(" | ".join(columns))
            print("-" * 60)

            for row in rows:
                print(" | ".join(str(value) for value in row))

            if not rows:
                print("No records found.")

        else:
            print("Statement executed successfully.")

    print("\n" + "=" * 60)
    print("ALL SQL QUERIES EXECUTED SUCCESSFULLY!")

except sqlite3.Error as error:
    print("\nSQL ERROR:", error)

finally:
    conn.close()
