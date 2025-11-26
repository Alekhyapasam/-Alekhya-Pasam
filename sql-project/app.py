import sqlite3
import pandas as pd

# Connect to DB
conn = sqlite3.connect("company.db")

print("🔍 Employees table:")
df = pd.read_sql_query("SELECT * FROM employees;", conn)
print(df)

print("\n💰 Employees earning above 70k:")
df2 = pd.read_sql_query("""
SELECT name, department, salary
FROM employees
WHERE salary > 70000;
""", conn)
print(df2)

print("\n📊 Salary by department:")
df3 = pd.read_sql_query("""
SELECT department, SUM(salary) AS total_salary
FROM employees GROUP BY department;
""", conn)
print(df3)

conn.close()

