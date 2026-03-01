import pandas as pd

# Day 1: Setup & Load Data
data = pd.read_csv("sales_data.csv")
print("Data loaded successfully!")

# Day 2: Explore Data
print(data.shape)
print(data.columns)
print(data.dtypes)
print(data.head())

# Day 3: Clean Data
data = data.drop_duplicates()
data = data.fillna(0)
print("Cleaned data shape:", data.shape)

# Day 4: Analyze Sales
total_revenue = data["Total_Sales"].sum()
print("Total Revenue:", total_revenue)

product_revenue = data.groupby("Product")["Total_Sales"].sum()
best_product = product_revenue.idxmax()
best_product_sales = product_revenue.max()   # ✅ Added

regional_sales = data.groupby("Region")["Total_Sales"].sum()  # ✅ Added

print("Best Product:", best_product)

# Day 5: Create Report
report = f"""
# 📊 Sales Analysis Report

## Overview
This report summarizes sales performance across products and regions.

## Key Metrics
- **Total Revenue:** ₹{total_revenue:,.2f}
- **Best-Selling Product:** {best_product} (₹{best_product_sales:,.2f})

## Regional Breakdown
{regional_sales.to_string()}

## Insights
- {best_product} dominates sales performance.
- Regional variation shows where marketing focus could be applied.
"""

# Save report
with open("analysis_report.md", "w", encoding="utf-8") as f:
    f.write(report)

print("Report generated: analysis_report.md")