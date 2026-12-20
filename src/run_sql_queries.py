
import sqlite3
from pathlib import Path

project_folder = Path(__file__).resolve().parent.parent

db_path = project_folder / "database" / "employee_salary.db"
sql_path = project_folder / "sql" / "queries.sql"

connection = sqlite3.connect(db_path)
cursor = connection.cursor()

# Read SQL file
sql_text = sql_path.read_text(encoding="utf-8")

# Split and execute individual queries
queries = [
    query.strip()
    for query in sql_text.split(";")
    if query.strip()
]

for number, query in enumerate(queries, start=1):
    print("\n" + "=" * 60)
    print(f"QUERY {number} RESULTS")
    print("=" * 60)

    cursor.execute(query)

    # Display column names
    columns = [description[0] for description in cursor.description]
    print(" | ".join(columns))
    print("-" * 60)

    # Display query results
    rows = cursor.fetchall()

    for row in rows:
        print(" | ".join(str(value) for value in row))

    print("Total rows:", len(rows))

connection.close()

print("\nAll SQL queries executed successfully!")
