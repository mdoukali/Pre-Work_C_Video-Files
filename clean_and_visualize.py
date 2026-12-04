# Clean and Visualize

import os
import pandas as pd
import matplotlib
matplotlib.use("Agg")   # saves to file without needing a display
import matplotlib.pyplot as plt

messy = pd.DataFrame({
    "product": ["Widget A", "Widget B", "widget a", "Widget C", "Widget B",
                "Widget A", " Widget C", "Widget D", None, "Widget A"],
    "sales": ["150", "200", "175", "300", "200",
              "180", "250", "abc", "100", "-50"],
    "date": ["2025-01-01", "2025-01-01", "2025-01-02", "2025-01-02", "2025-01-03",
             "2025-01-03", "2025-01-04", "2025-01-04", "2025-01-05", "2025-01-05"],
    "region": ["North", "South", "north", "East", "South",
               "West", "east", "North", "South", "West"],
})

df = messy.copy()

# TODO Step 1: Drop rows where product is null/None.
df = df.dropna()

# TODO Step 2: Standardize product names — strip whitespace, then title case.
df["product"] = df["product"].str.strip().str.title()

# TODO Step 3: Standardize region — title case is enough.
df["region"] = df["region"].str.title()

# TODO Step 4: Convert sales to numeric. Non-numeric strings become NaN.
df["sales"] = pd.to_numeric(df["sales"], errors="coerce")

# TODO Step 5: Remove rows where sales < 0 (negative values are data errors).
df = df[df["sales"] >= 0]

# TODO Step 6: Drop duplicate rows (same product, same sales, same date, same region).
df = df.drop_duplicates()

# TODO Step 7: Parse the date column to datetime type.
df["date"] = pd.to_datetime(df["date"], errors="coerce")

print("\n" + "=" * 60)
print("AFTER CLEANING")
print("=" * 60)

# TODO: print shape and the cleaned df
print(df.shape, df)

# ============================================================
# TASK 2 — ANALYZE & VISUALIZE
# Create at least 2 charts using plt.subplots().
# ============================================================

# TODO: compute total sales by product and daily sales totals, e.g.:

# TODO: create a figure with subplots, e.g.:

# Chart 1: Bar chart — total sales by product
plt.figure(figsize=(8, 5))
plt.bar(df["product"], df["sales"], color="steelblue")
plt.title("Total Sales by Product")
plt.xlabel("Product")
plt.ylabel("Sales")
plt.tight_layout()
plt.savefig("productsales.png", dpi=150)
plt.show()

# Chart 2: Line chart — daily sales trend
plt.figure(figsize=(8, 5))
plt.plot(df["date"], df["sales"], marker="o", color="coral", linewidth=2)
plt.title("Daily Sales Trend")
plt.xlabel("Dates")
plt.ylabel("Daily Sales")
plt.tight_layout()
plt.savefig("dailysalestrend.png", dpi=150)
plt.show()

# Chart 3 (Bonus): Histogram — sales distribution

# ============================================================
# TASK 3 — SAVE the chart
# ============================================================

output_dir = os.path.join(os.path.dirname(__file__), "output")
os.makedirs(output_dir, exist_ok=True)
output_path = os.path.join(output_dir, "charts.png")

# TODO: Save the file
plt.savefig(output_path, dpi=120, bbox_inches="tight")
plt.close()

# TODO: print where charts are saved it
print(f"Charts saved to: {output_path}")
