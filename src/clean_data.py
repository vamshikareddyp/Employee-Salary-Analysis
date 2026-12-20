
import pandas as pd
from pathlib import Path

# ==========================================
# STEP 1: SET PROJECT PATHS
# ==========================================

project_folder = Path(__file__).resolve().parent.parent

input_file = project_folder / "dataset" / "WA_Fn-UseC_-HR-Employee-Attrition.csv"

output_file = project_folder / "dataset" / "cleaned_employee_data.csv"

outlier_file = project_folder / "dataset" / "outlier_report.csv"


# ==========================================
# STEP 2: LOAD ORIGINAL DATASET
# ==========================================

df = pd.read_csv(input_file)

print("Original dataset shape:", df.shape)


# ==========================================
# STEP 3: REMOVE DUPLICATE RECORDS
# ==========================================

duplicates = df.duplicated().sum()

print("\nDuplicate records found:", duplicates)

df = df.drop_duplicates()


# ==========================================
# STEP 4: HANDLE MISSING VALUES
# ==========================================

for column in df.columns:

    if df[column].isnull().sum() > 0:

        if pd.api.types.is_numeric_dtype(df[column]):
            df[column] = df[column].fillna(df[column].median())

        else:
            mode_value = df[column].mode()

            if not mode_value.empty:
                df[column] = df[column].fillna(mode_value[0])

print("\nMissing values after cleaning:")
print(df.isnull().sum().sum())


# ==========================================
# STEP 5: CLEAN TEXT VALUES
# ==========================================

for column in df.select_dtypes(include=["object", "str"]).columns:

    df[column] = df[column].str.strip()


# ==========================================
# STEP 6: REMOVE CONSTANT COLUMNS
# ==========================================

constant_columns = [
    column for column in df.columns
    if df[column].nunique(dropna=False) <= 1
]

print("\nConstant columns removed:", constant_columns)

df = df.drop(columns=constant_columns)


# ==========================================
# STEP 7: CHECK INVALID VALUES
# ==========================================

invalid_salary = (df["MonthlyIncome"] <= 0).sum()

invalid_experience = (df["TotalWorkingYears"] < 0).sum()

invalid_age = (df["Age"] <= 0).sum()

print("\nInvalid salary records:", invalid_salary)
print("Invalid experience records:", invalid_experience)
print("Invalid age records:", invalid_age)


# ==========================================
# STEP 8: IDENTIFY OUTLIERS USING IQR
# ==========================================

outlier_results = []

for column in ["MonthlyIncome", "TotalWorkingYears"]:

    Q1 = df[column].quantile(0.25)
    Q3 = df[column].quantile(0.75)

    IQR = Q3 - Q1

    lower_limit = Q1 - 1.5 * IQR
    upper_limit = Q3 + 1.5 * IQR

    outliers = (
        (df[column] < lower_limit) |
        (df[column] > upper_limit)
    )

    outlier_results.append({
        "Column": column,
        "Q1": Q1,
        "Q3": Q3,
        "IQR": IQR,
        "Lower_Limit": lower_limit,
        "Upper_Limit": upper_limit,
        "Outlier_Count": int(outliers.sum())
    })

    print(f"\n{column} outlier count:", outliers.sum())
    print("Lower limit:", lower_limit)
    print("Upper limit:", upper_limit)


# Save outlier report
outlier_df = pd.DataFrame(outlier_results)

outlier_df.to_csv(outlier_file, index=False)


# ==========================================
# STEP 9: RENAME EMPLOYEE IDENTIFIER
# ==========================================

df = df.rename(columns={
    "EmployeeNumber": "Employee_ID"
})


# ==========================================
# STEP 10: CREATE DESIGNATION COLUMN
# ==========================================

df["Designation"] = (
    "Job Level " + df["JobLevel"].astype(str)
)


# ==========================================
# STEP 11: CREATE EXPERIENCE GROUP
# ==========================================

df["Experience_Group"] = pd.cut(
    df["TotalWorkingYears"],
    bins=[-1, 5, 10, 15, 20, float("inf")],
    labels=[
        "0-5 Years",
        "6-10 Years",
        "11-15 Years",
        "16-20 Years",
        "Above 20 Years"
    ]
)


# ==========================================
# STEP 12: SAVE CLEANED DATASET
# ==========================================

df.to_csv(output_file, index=False)


# ==========================================
# STEP 13: DISPLAY FINAL RESULTS
# ==========================================

print("\n========== DATA CLEANING COMPLETED ==========")

print("\nFinal dataset shape:", df.shape)

print("\nFinal dataset columns:")
print(df.columns.tolist())

print("\nMissing values remaining:", df.isnull().sum().sum())

print("\nDuplicate rows remaining:", df.duplicated().sum())

print("\nDepartment distribution:")
print(df["Department"].value_counts())

print("\nExperience group distribution:")
print(df["Experience_Group"].value_counts())

print("\nCleaned dataset saved at:")
print(output_file)

print("\nOutlier report saved at:")
print(outlier_file)

print("\n========== STEP 4 SUCCESSFUL ==========")
