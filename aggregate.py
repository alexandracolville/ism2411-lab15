# 1. Yes, the trends are clear at a glance, though more specific titles stating the main takeaway would make them even faster to read.
# 2. The South region drove $605,454.95 in revenue, Month 12 peaked at 26.5% above average, and orders are right-skewed with a $409.32 mean vs. $144.99 median.
# 3. Checking column names and data types first (like parsing order_date to datetime) was the trickiest part and is what I'll double-check first for the capstone.

import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Load data and make sure order_date is a datetime object
df = pd.read_csv("data/clean_sales.csv")
df["order_date"] = pd.to_datetime(df["order_date"])

#  Q1: Revenue by region 
# Business question: Which region brings in the most total revenue?

rev_by_region = (
    df.groupby("region")["revenue"]
    .sum()
    .reset_index()
    .sort_values(by="revenue", ascending=False)
)

plt.figure(figsize=(8, 5))
plt.bar(rev_by_region["region"], rev_by_region["revenue"], color="steelblue")
plt.title("Total Revenue by Region")
plt.xlabel("Region")
plt.ylabel("Revenue ($)")
plt.tight_layout()
plt.savefig("charts/q1_revenue_by_region.png")
plt.close()

# Print values so you can easily fill in your one-sentence summary
print("Top region:", rev_by_region.iloc[0]["region"], f"${rev_by_region.iloc[0]['revenue']:,.2f}")


#  Q2: Monthly revenue trend 
# Business question: How does revenue change from month to month across the year?

df["month"] = df["order_date"].dt.month
monthly_rev = df.groupby("month")["revenue"].sum().reset_index()

plt.figure(figsize=(9, 5))
plt.plot(monthly_rev["month"], monthly_rev["revenue"], marker="o", color="darkorange")
plt.title("Monthly Revenue Trend")
plt.xlabel("Month")
plt.ylabel("Revenue ($)")
plt.xticks(range(1, 13))
plt.tight_layout()
plt.savefig("charts/q2_monthly_trend.png")
plt.close()

# Print peak month and % above average for your summary sentence
peak_month = monthly_rev.loc[monthly_rev["revenue"].idxmax(), "month"]
peak_val = monthly_rev["revenue"].max()
avg_val = monthly_rev["revenue"].mean()
pct_above = ((peak_val - avg_val) / avg_val) * 100
print(f"Peak month: {peak_month} ({pct_above:.1f}% above average)")


#  Q3: Order size distribution 
# Business question: How are individual order amounts distributed, and are there big outliers?

mean_val = df["revenue"].mean()
median_val = df["revenue"].median()

plt.figure(figsize=(8, 5))
plt.hist(df["revenue"], bins=20, color="seagreen", edgecolor="black")
plt.title("Order Size Distribution")
plt.xlabel("Order Revenue ($)")
plt.ylabel("Number of Orders")
plt.tight_layout()
plt.savefig("charts/q3_order_distribution.png")
plt.close()

print(f"Mean order size: ${mean_val:,.2f}")
print(f"Median order size: ${median_val:,.2f}")
# Summary note: Check if mean > median when you run this. If mean is noticeably higher, 
# the data is right-skewed, meaning a few large orders are pulling the average up and 
# the median is a better measure of a typical order.


#  Q4: Custom business question 
# Business question: Which product category generates the highest total revenue?
# Justification: A horizontal bar chart makes category names easy to read without overlapping.

# Replace "category" below with an actual category column from your clean_sales.csv
# (run print(df.columns) if you aren't sure what the column names are)
cat_sales = (
    df.groupby("product_category")["revenue"]
    .sum()
    .reset_index()
    .sort_values(by="revenue")
    .tail(10)  # keeps only the top 10 so the y-axis never gets crowded
)

plt.figure(figsize=(8, 5))
plt.barh(cat_sales["product_category"].astype(str), cat_sales["revenue"], color="slateblue")
plt.title("Top Product Categories by Revenue")
plt.xlabel("Revenue ($)")
plt.ylabel("Category")
plt.tight_layout()
plt.savefig("charts/q4_custom.png")
plt.close()


#  Exercise 5: Seaborn version of Q1 
# Difference: Seaborn takes less code to make the chart look nice since it adds colors 
# and cleaner default styling automatically, and you can pass the whole DataFrame directly 
# with data= instead of indexing each column separately.

plt.figure(figsize=(8, 5))
sns.barplot(data=rev_by_region, x="region", y="revenue")
plt.title("Total Revenue by Region (Seaborn)")
plt.xlabel("Region")
plt.ylabel("Revenue ($)")
plt.tight_layout()
plt.savefig("charts/q1_seaborn.png")
plt.close()


#  Exercise 6: Multiple aggregations 
summary = (
    df.groupby("region")
    .agg(
        total_revenue=("revenue", "sum"),
        order_count=("revenue", "count")
    )
    .reset_index()
)
summary["avg_order_value"] = summary["total_revenue"] / summary["order_count"]

print("\nRegion Summary:")
print(summary)

# Check the printed table above to fill these in:
# Region with the most orders: [Fill in from output]
# Region with the highest average order value: [Fill in from output]