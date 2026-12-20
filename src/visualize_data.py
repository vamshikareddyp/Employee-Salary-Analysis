
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from pathlib import Path

# ==========================================
# STEP 1: LOAD CLEANED DATASET
# ==========================================

project_folder = Path(__file__).resolve().parent.parent

file_path = project_folder / "dataset" / "cleaned_employee_data.csv"

df = pd.read_csv(file_path)

# Create folder to store charts
chart_folder = project_folder / "static" / "charts"
chart_folder.mkdir(parents=True, exist_ok=True)

# Set chart style
sns.set_theme(style="whitegrid")

print("Cleaned dataset loaded successfully!")
print("Total employees:", len(df))


# ==========================================
# CHART 1: DEPARTMENT-WISE AVERAGE SALARY
# ==========================================

plt.figure(figsize=(10, 6))

department_salary = (
    df.groupby("Department")["MonthlyIncome"]
    .mean()
    .sort_values(ascending=False)
)

ax = sns.barplot(
    x=department_salary.index,
    y=department_salary.values
)

ax.set_title("Average Monthly Income by Department",
             fontsize=15)

ax.set_xlabel("Department")
ax.set_ylabel("Average Monthly Income (Dataset Units)")

plt.xticks(rotation=15)
plt.tight_layout()

plt.savefig(
    chart_folder / "department_salary.png",
    dpi=300
)

plt.show()
plt.close()


# ==========================================
# CHART 2: EXPERIENCE VS AVERAGE SALARY
# ==========================================

plt.figure(figsize=(10, 6))

experience_order = [
    "0-5 Years",
    "6-10 Years",
    "11-15 Years",
    "16-20 Years",
    "Above 20 Years"
]

experience_salary = (
    df.groupby("Experience_Group", observed=False)["MonthlyIncome"]
    .mean()
    .reindex(experience_order)
)

sns.lineplot(
    x=experience_salary.index,
    y=experience_salary.values,
    marker="o",
    linewidth=2.5
)

plt.title("Experience vs Average Monthly Income", fontsize=15)
plt.xlabel("Work Experience")
plt.ylabel("Average Monthly Income (Dataset Units)")
plt.xticks(rotation=15)
plt.tight_layout()

plt.savefig(
    chart_folder / "experience_salary.png",
    dpi=300
)

plt.show()
plt.close()


# ==========================================
# CHART 3: DESIGNATION-WISE AVERAGE SALARY
# ==========================================

plt.figure(figsize=(9, 6))

designation_salary = (
    df.groupby("Designation")["MonthlyIncome"]
    .mean()
    .sort_values(ascending=False)
)

sns.barplot(
    x=designation_salary.index,
    y=designation_salary.values
)

plt.title("Average Monthly Income by Designation", fontsize=15)
plt.xlabel("Designation")
plt.ylabel("Average Monthly Income (Dataset Units)")
plt.tight_layout()

plt.savefig(
    chart_folder / "designation_salary.png",
    dpi=300
)

plt.show()
plt.close()


# ==========================================
# CHART 4: JOB ROLE-WISE AVERAGE SALARY
# ==========================================

plt.figure(figsize=(12, 7))

job_salary = (
    df.groupby("JobRole")["MonthlyIncome"]
    .mean()
    .sort_values(ascending=False)
)

sns.barplot(
    x=job_salary.values,
    y=job_salary.index
)

plt.title("Average Monthly Income by Job Role", fontsize=15)
plt.xlabel("Average Monthly Income (Dataset Units)")
plt.ylabel("Job Role")
plt.tight_layout()

plt.savefig(
    chart_folder / "jobrole_salary.png",
    dpi=300
)

plt.show()
plt.close()


# ==========================================
# DISPLAY IMPORTANT INSIGHTS
# ==========================================

print("\n========== SALARY ANALYSIS RESULTS ==========")

print("\n1. Department-wise Average Monthly Income:")
print(department_salary.round(2))

print("\n2. Experience-wise Average Monthly Income:")
print(experience_salary.round(2))

print("\n3. Designation-wise Average Monthly Income:")
print(designation_salary.round(2))

print("\n4. Job Role-wise Average Monthly Income:")
print(job_salary.round(2))

print("\n========== VISUALIZATION COMPLETED ==========")

print("\nAll four charts saved in:")
print(chart_folder)
