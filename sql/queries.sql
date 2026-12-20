
-- QUERY 1: Department-wise average monthly income
SELECT
    Department,
    COUNT(*) AS Total_Employees,
    ROUND(AVG(MonthlyIncome), 2) AS Average_Income
FROM employees
GROUP BY Department
ORDER BY Average_Income DESC;


-- QUERY 2: Experience group-wise average monthly income
SELECT
    Experience_Group,
    COUNT(*) AS Total_Employees,
    ROUND(AVG(MonthlyIncome), 2) AS Average_Income
FROM employees
GROUP BY Experience_Group
ORDER BY
    CASE Experience_Group
        WHEN '0-5 Years' THEN 1
        WHEN '6-10 Years' THEN 2
        WHEN '11-15 Years' THEN 3
        WHEN '16-20 Years' THEN 4
        WHEN 'Above 20 Years' THEN 5
    END;


-- QUERY 3: Designation-wise average monthly income
SELECT
    Designation,
    COUNT(*) AS Total_Employees,
    ROUND(AVG(MonthlyIncome), 2) AS Average_Income
FROM employees
GROUP BY Designation
ORDER BY Average_Income DESC;


-- QUERY 4: Job role-wise average monthly income
SELECT
    JobRole,
    COUNT(*) AS Total_Employees,
    ROUND(AVG(MonthlyIncome), 2) AS Average_Income
FROM employees
GROUP BY JobRole
ORDER BY Average_Income DESC;


-- QUERY 5: Top 10 highest-paid employees
SELECT
    Employee_ID,
    Department,
    JobRole,
    Designation,
    MonthlyIncome
FROM employees
ORDER BY MonthlyIncome DESC
LIMIT 10;


-- QUERY 6: Department-wise minimum and maximum monthly income
SELECT
    Department,
    MIN(MonthlyIncome) AS Minimum_Income,
    MAX(MonthlyIncome) AS Maximum_Income
FROM employees
GROUP BY Department
ORDER BY Maximum_Income DESC;


-- QUERY 7: Average monthly income by department and designation
SELECT
    Department,
    Designation,
    COUNT(*) AS Total_Employees,
    ROUND(AVG(MonthlyIncome), 2) AS Average_Income
FROM employees
GROUP BY Department, Designation
ORDER BY Department, Average_Income DESC;
