
import pandas as pd
import sqlite3
from pathlib import Path

# Find project folder
project_folder = Path(__file__).resolve().parent.parent

# File paths
csv_path = project_folder / "dataset" / "cleaned_employee_data.csv"
database_folder = project_folder / "database"
database_folder.mkdir(parents=True, exist_ok=True)

db_path = database_folder / "employee_salary.db"

# Read cleaned dataset
df = pd.read_csv(csv_path)

print("Cleaned dataset loaded successfully!")
print("Number of records:", len(df))

# Connect to SQLite database
connection = sqlite3.connect(db_path)

# Store dataset as a database table
df.to_sql(
    "employees",
    connection,
    if_exists="replace",
    index=False
)

# Verify database table
cursor = connection.cursor()
cursor.execute("SELECT COUNT(*) FROM employees")
record_count = cursor.fetchone()[0]

print("\nDatabase created successfully!")
print("Table name: employees")
print("Records stored:", record_count)
print("Database location:", db_path)

connection.close()
