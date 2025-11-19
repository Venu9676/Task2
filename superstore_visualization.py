
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

df = pd.read_csv("Sample - Superstore.csv", encoding="latin-1")

df.dropna(inplace=True)
df["Order Date"] = pd.to_datetime(df["Order Date"])
df["Month"] = df["Order Date"].dt.to_period("M")

# Total Sales by Category
category_sales = df.groupby("Category")["Sales"].sum().reset_index()
plt.figure(figsize=(8,5))
plt.bar(category_sales["Category"], category_sales["Sales"])
plt.title("Total Sales by Category")
plt.xlabel("Category")
plt.ylabel("Sales")
plt.tight_layout()
plt.savefig("1_total_sales_by_category.png")
plt.close()

# Sales by Subcategory
subcat_sales = df.groupby("Sub-Category")["Sales"].sum().reset_index().sort_values("Sales", ascending=False)
plt.figure(figsize=(10,6))
plt.barh(subcat_sales["Sub-Category"], subcat_sales["Sales"])
plt.title("Sales by Sub-category")
plt.xlabel("Sales")
plt.ylabel("Sub-Category")
plt.tight_layout()
plt.savefig("2_sales_by_subcategory.png")
plt.close()

# Profit vs Sales
plt.figure(figsize=(8,5))
plt.scatter(df["Sales"], df["Profit"])
plt.title("Profit vs Sales")
plt.xlabel("Sales")
plt.ylabel("Profit")
plt.tight_layout()
plt.savefig("3_profit_vs_sales.png")
plt.close()

# Monthly Sales Trend
monthly_sales = df.groupby("Month")["Sales"].sum().reset_index()
plt.figure(figsize=(10,5))
plt.plot(monthly_sales["Month"].astype(str), monthly_sales["Sales"], marker="o")
plt.title("Monthly Sales Trend")
plt.xlabel("Month")
plt.ylabel("Sales")
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig("4_monthly_sales_trend.png")
plt.close()
