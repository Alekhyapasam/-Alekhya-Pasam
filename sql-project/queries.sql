-- SQL Project — Alekhya Pasam

-- 1. View all employees
SELECT * FROM employees;

-- 2. Employees with salary above 70k
SELECT name, department, salary
FROM employees
WHERE salary > 70000;

-- 3. Total salary by department
SELECT department, SUM(salary) AS total_salary
FROM employees
GROUP BY department;

-- 4. Highest paid employee
SELECT name, salary
FROM employees
ORDER BY salary DESC
LIMIT 1;



