
from flask import Flask, render_template
import sqlite3
from pathlib import Path

# Project paths
project_folder = Path(__file__).resolve().parent.parent
database_path = project_folder / "database" / "employee_salary.db"

# Flask configuration
app = Flask(
    __name__,
    template_folder=str(project_folder / "templates"),
    static_folder=str(project_folder / "static")
)

# Database connection
def get_database_connection():
    connection = sqlite3.connect(database_path)
    connection.row_factory = sqlite3.Row
    return connection


# Main dashboard page
@app.route("/")
def home():

    connection = get_database_connection()
    cursor = connection.cursor()

    # Summary
    cursor.execute("""
        SELECT
            COUNT(*) AS total_employees,
            ROUND(AVG(MonthlyIncome), 2) AS average_income
        FROM employees
    """)
    summary = cursor.fetchone()

    # Department-wise salary
    cursor.execute("""
        SELECT
            Department,
            COUNT(*) AS total_employees,
            ROUND(AVG(MonthlyIncome), 2) AS average_income
        FROM employees
        GROUP BY Department
        ORDER BY average_income DESC
    """)
    departments = cursor.fetchall()

    # Experience-wise salary
    cursor.execute("""
        SELECT
            Experience_Group,
            COUNT(*) AS total_employees,
            ROUND(AVG(MonthlyIncome), 2) AS average_income
        FROM employees
        GROUP BY Experience_Group
        ORDER BY
            CASE Experience_Group
                WHEN '0-5 Years' THEN 1
                WHEN '6-10 Years' THEN 2
                WHEN '11-15 Years' THEN 3
                WHEN '16-20 Years' THEN 4
                WHEN 'Above 20 Years' THEN 5
            END
    """)
    experience = cursor.fetchall()

    # Job role-wise salary
    cursor.execute("""
        SELECT
            JobRole,
            ROUND(AVG(MonthlyIncome), 2) AS average_income
        FROM employees
        GROUP BY JobRole
        ORDER BY average_income DESC
    """)
    job_roles = cursor.fetchall()

    # Top 10 highest-paid employees
    cursor.execute("""
        SELECT
            Employee_ID,
            Department,
            JobRole,
            Designation,
            MonthlyIncome
        FROM employees
        ORDER BY MonthlyIncome DESC
        LIMIT 10
    """)
    top_employees = cursor.fetchall()

    connection.close()

    return render_template(
        "index.html",
        summary=summary,
        departments=departments,
        experience=experience,
        job_roles=job_roles,
        top_employees=top_employees
    )


if __name__ == "__main__":
    app.run(debug=True)