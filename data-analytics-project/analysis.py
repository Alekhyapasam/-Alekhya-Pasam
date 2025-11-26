import pandas as pd
import matplotlib.pyplot as plt

print("🔍 Loading dataset...")
df = pd.read_csv("employees.csv")

print("\n📊 Dataset Preview:")
print(df.head())

print("\n📈 Summary Statistics:")
print(df.describe())

# Clean data (if needed)
print("\n🧹 Checking for missing values:")
print(df.isnull().sum())

# Visualization 1: Age distribution
plt.figure(figsize=(6,4))
plt.hist(df['age'], bins=5, edgecolor='black')
plt.title("Age Distribution")
plt.xlabel("Age")
plt.ylabel("Count")
plt.savefig("age_distribution.png")
plt.close()

# Visualization 2: Salary comparison
plt.figure(figsize=(6,4))
plt.bar(df['name'], df['salary'], color='skyblue')
plt.title("Salary by Employee")
plt.xlabel("Employee")
plt.ylabel("Salary")
plt.savefig("salary_chart.png")
plt.close()

print("\n📁 Charts saved: age_distribution.png, salary_chart.png")


