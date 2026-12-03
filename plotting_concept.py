# matplotlib

import pandas as pd
import matplotlib.pyplot as plt
import numpy as np

df = pd.DataFrame()
# Detect missing values (this will show up as NaN)
print(df.isnull().sum())    # Count missing values per column
print(df.isnull().mean())   # Percentage missing per column

# Strategies for handling them:

# Drop rows: df.dropna() - if missing data makes the row useless
# Drop specific rows: df.dropna(subset=["name", "email"]) - only drop if certain columns are missing
# Drop columns: df.drop(columns=["bad_column"]) - if a column is mostly empty
# Fill with a value: df["col"].fillna(0) or df["col"].fillna(df["col"].mean())
# Fill forward/backward: df["col"].fillna(method="ffill") - carry the last known value forward

# Detect duplicates

print(df.duplicated().sum())    # Total duplicate rows
print(df.duplicated(subset=["email"]))  # Duplicates based on email only

# Remove duplicates

df_clean = df.drop_duplicates()     # Exact duplicate rows
df_clean = df.drop_duplicates(subset=["email"])     # Dedup by specific column
df_clean = df.drop_duplicates(subset=["email"], keep="last")    # Keep last occurrence

# Convert to numeric (invalid values become NaN)
# df["price"] = pd.to_numeric(df["price"], errors="coerce")

# # Convert to datetime (invalid dates become NaT - "Not a Time")
# # df["date"] = pd.to_datetime(df["date"], errors="coerce")

# # Strip whitespace
# df["city"] = df["city"].str.title()     # "new york" -> "New York"
# df["email"] = df["email"].str.lower()   # "Alice@CO.COM" -> "alice@co.com"

# # Replace variations
# df["status"] = df["status"].replace({"Y": "Yes", "y": "Yes", "N": "No", "n": "No"})

# # Find suspicious values
# print(df[df["age"] > 120])
# print(df[df["salary"] < 0])

# # Replace invalid values with NaN
# df.loc[df["age"] > 120, "age"] = pd.NA
# df.loc[df["salary"] < 0, "salary"] = pd.NA

# Bar Chart

departments = ["Engineering", "Sales", "Marketing", "Support"]
headcount = [45, 30, 20, 15]

plt.figure(figsize=(8, 5))
plt.bar(departments, headcount, color="steelblue")
plt.title("Employees by Department")
plt.xlabel("Department")
plt.ylabel("Headcount")
plt.tight_layout()      # Prevent labels from being cut off
plt.savefig("headcount.png", dpi=150)   # Save to file
plt.show()

# Line Chart

dates = ["Jan", "Feb", "Mar", "Apr", "May", "Jun"]
revenue = [12000, 15000, 13500, 18000, 22000, 19500]

plt.figure(figsize = (8, 5))
plt.plot(dates, revenue, marker="o", color="coral", linewidth=2)
plt.title("Monthly Revenue")
plt.xlabel("Month")
plt.ylabel("Revenue ($)")
plt.grid(True, alpha=0.3)   # Light gridlines for readability
plt.tight_layout()
plt.show()

# Histogram

salaries = [45000, 52000, 58000, 62000, 65000, 68000, 70000, 72000, 75000, 78000, 82000, 88000, 95000, 110000, 150000]

plt.figure(figsize=(8, 5))
plt.hist(salaries, bins=8, color="seagreen", edgecolor="black")
plt.title("Salary Distribution")
plt.xlabel("Salary ($)")
plt.ylabel("Number of Employees")
plt.tight_layout()
plt.show()

# The Rule
# Choose the chart type based on what question you're answering:

# "How do these categories compare?" → Bar chart
# "How has this changed over time?" → Line chart
# "How is this variable distributed?" → Histogram

fig, axes = plt.subplots(1, 3, figsize=(15, 5))     # 1 row, 3 columns

# Chart 1
axes[0].bar(departments, headcount, color="steelblue")
axes[0].set_title("Headcount by Department")

# Chart 2
axes[1].plot(dates, revenue, marker="o", color="coral")
axes[1].set_title("Monthly Revenue")

# Chart 3
axes[2].hist(salaries, bins=8, color="seagreen", edgecolor="black")
axes[2].set_title("Salary Distribution")

plt.tight_layout()
plt.savefig("dashboard.png", dpi=150)

plt.show()

plt.savefig("my_chart.png", dpi=150, bbox_inches="tight")
# dpi=150: good resolution for presentations
# bbox_inches="tight": prevents labels from being cut off