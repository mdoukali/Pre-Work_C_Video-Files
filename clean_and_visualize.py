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

# TODO Step 1: Drop rows where product is null/None.
# messy["product"] = 

# TODO Step 2: Standardize product names — strip whitespace, then title case.

# TODO Step 3: Standardize region — title case is enough.

# TODO Step 4: Convert sales to numeric. Non-numeric strings become NaN.

# TODO Step 5: Remove rows where sales < 0 (negative values are data errors).

# TODO Step 6: Drop duplicate rows (same product, same sales, same date, same region).

# TODO Step 7: Parse the date column to datetime type.

print("\n" + "=" * 60)
print("AFTER CLEANING")
print("=" * 60)
# TODO: print shape and the cleaned df


# ============================================================
# TASK 2 — ANALYZE & VISUALIZE
# Create at least 2 charts using plt.subplots().
# ============================================================

# TODO: compute total sales by product and daily sales totals, e.g.:


# TODO: create a figure with subplots, e.g.:

# Chart 1: Bar chart — total sales by product


# Chart 2: Line chart — daily sales trend


# Chart 3 (Bonus): Histogram — sales distribution





# ============================================================
# TASK 3 — SAVE the chart
# ============================================================

output_dir = os.path.join(os.path.dirname(__file__), "output")
os.makedirs(output_dir, exist_ok=True)
output_path = os.path.join(output_dir, "charts.png")

# TODO: Save the file
# TODO: print where charts are saved it
# 