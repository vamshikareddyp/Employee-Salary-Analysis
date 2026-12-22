
# Employee Salary and HR Data Analysis

A Python-based data analysis project exploring employee and HR data using data processing, SQL queries, and visualisation.

## Project Overview

This project works with employee-related data to support data inspection, cleaning, database operations, SQL analysis, and visualisation.

The repository includes the original HR dataset, processed data files, database resources, SQL queries, and Python scripts.

## Features

- Employee dataset inspection
- Data cleaning and preprocessing
- SQLite database creation
- SQL-based data analysis
- Data visualisation
- Flask-based application interface
- Processed dataset and outlier report


## Screenshots

### Dataset Inspection
![Dataset Inspection](screenshots/data-inspection.png)

### Data Cleaning
![Data Cleaning Output](screenshots/cleaning-output.png)

### SQL Query Results
![SQL Query Results](screenshots/sql-output.png)

### Data Visualisations
![Data Visualisations](static/charts/department_salary.png)

![Experience Salary Analysis](static/charts/experience_salary.png)

![Designation Salary Analysis](static/charts/designation_salary.png)

![Job Role Salary Analysis](static/charts/jobrole_salary.png)

### Dashboard
![Employee Salary Dashboard](screenshots/dashboard.png)

## Technology Stack

- Python
- Pandas
- NumPy
- Flask
- SQLite
- SQL
- Matplotlib
- Seaborn

## Project Structure

```text
Employee-Salary-Analysis/
├── database/
├── dataset/
├── sql/
├── src/
├── static/
├── templates/
├── requirements.txt
└── README.md
```

## Setup

1. Install Python.
2. Clone or download this repository.
3. Open a terminal in the project folder.
4. Install dependencies:

```bash
pip install -r requirements.txt
```

5. Explore the Python scripts inside `src/`.
6. Run the relevant data-processing, database, SQL, and visualisation scripts.

## Main Scripts

- `inspect_data.py` – Inspects the dataset.
- `clean_data.py` – Performs data cleaning.
- `create_database.py` – Creates the database.
- `run_sql_queries.py` – Executes SQL queries.
- `visualize_data.py` – Creates data visualisations.
- `app.py` – Flask application.

## Data Files

The dataset folder includes the HR employee attrition dataset and processed data files.

The database folder contains the SQLite database.

## Future Improvements

- Interactive analytics dashboard
- Additional employee metrics
- Improved data visualisations
- More detailed SQL analysis
- Automated data-quality checks

## Limitations

Analysis results depend on the available dataset, data quality, and selected methods.

## Project Information

Student data analysis project demonstrating Python, SQL, data processing, and visualisation.
