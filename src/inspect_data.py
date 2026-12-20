
import pandas as pd
from pathlib import Path

# STEP 1: Find the project folder
project_folder = Path(__file__).resolve().parent.parent

# STEP 2: Load the Kaggle dataset
file_path = project_folder / "dataset" / "WA_Fn-UseC_-HR-Employee-Attrition.csv"

df = pd.read_csv(file_path)

# STEP 3: Display dataset information
print("\n========== EMPLOYEE SALARY ANALYSIS ==========")

print("\n1. DATASET SHAPE")
print("Number of rows:", df.shape[0])
print("Number of columns:", df.shape[1])

# STEP 4: Display first five records
print("\n2. FIRST FIVE EMPLOYEE RECORDS")
print(df.head())

# STEP 5: Display column names
print("\n3. COLUMN NAMES")
print(df.columns.tolist())

# STEP 6: Display data types
print("\n4. DATA TYPES")
print(df.dtypes)

# STEP 7: Check missing values
print("\n5. MISSING VALUES")
print(df.isnull().sum())

# STEP 8: Check duplicate records
print("\n6. DUPLICATE RECORDS")
print("Number of duplicate rows:", df.duplicated().sum())

# STEP 9: Statistical summary
print("\n7. STATISTICAL SUMMARY")
print(df.describe())

# STEP 10: Department information
print("\n8. DEPARTMENT-WISE EMPLOYEE COUNT")
print(df["Department"].value_counts())

# STEP 11: Job role information
print("\n9. AVAILABLE JOB ROLES")
print(df["JobRole"].value_counts())

# STEP 12: Salary information
print("\n10. SALARY INFORMATION")
print("Minimum monthly salary:", df["MonthlyIncome"].min())
print("Maximum monthly salary:", df["MonthlyIncome"].max())
print("Average monthly salary:", round(df["MonthlyIncome"].mean(), 2))

# STEP 13: Experience information
print("\n11. EXPERIENCE INFORMATION")
print("Minimum experience:", df["TotalWorkingYears"].min())
print("Maximum experience:", df["TotalWorkingYears"].max())

print("\n========== DATASET INSPECTION COMPLETED ==========")
