import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Load dataset
df = pd.read_csv("Sample - Superstore.csv", encoding="latin1")

# Display first 5 rows
print(df.head())

# Dataset information
print(df.info())

# Check missing values
print(df.isnull().sum())

# Sales analysis
print("Total Sales:", df["Sales"].sum())
print("Total Profit:", df["Profit"].sum())

# Category wise sales
category_sales = df.groupby("Category")["Sales"].sum()

print(category_sales)

# Graph
category_sales.plot(kind="bar")
plt.title("Sales by Category")
plt.xlabel("Category")
plt.ylabel("Sales")
plt.show()
# Region wise sales
region_sales = df.groupby("Region")["Sales"].sum()

print("Region Wise Sales:")
print(region_sales)

# Region graph
region_sales.plot(kind="bar", color="green")
plt.title("Sales by Region")
plt.xlabel("Region")
plt.ylabel("Sales")
plt.show()
region_sales = df.groupby("Region")["Sales"].sum()

print("Region Wise Sales:")
print(region_sales)

region_sales.plot(kind="bar", color="green")
plt.title("Sales by Region")
plt.xlabel("Region")
plt.ylabel("Sales")
plt.show()

# Monthly Sales Analysis

df["Order Date"] = pd.to_datetime(df["Order Date"])

monthly_sales = df.groupby(df["Order Date"].dt.month)["Sales"].sum()

print("Monthly Sales:")
print(monthly_sales)

monthly_sales.plot(kind="line", marker="o")
plt.title("Monthly Sales Analysis")
plt.xlabel("Month")
plt.ylabel("Total Sales")
plt.grid()
plt.show()

# Monthly Sales Analysis

df["Order Date"] = pd.to_datetime(df["Order Date"])

monthly_sales = df.groupby(df["Order Date"].dt.month)["Sales"].sum()

print("Monthly Sales:")
print(monthly_sales)

monthly_sales.plot(kind="line", marker="o")
plt.title("Monthly Sales Analysis")
plt.xlabel("Month")
plt.ylabel("Total Sales")
plt.grid()
plt.show()

# Monthly Sales Analysis

df["Order Date"] = pd.to_datetime(df["Order Date"])

monthly_sales = df.groupby(df["Order Date"].dt.month)["Sales"].sum()

print("Monthly Sales:")
print(monthly_sales)

monthly_sales.plot(kind="line", marker="o")
plt.title("Monthly Sales Analysis")
plt.xlabel("Month")
plt.ylabel("Total Sales")
plt.grid()
plt.show()
# Category Wise Profit Analysis

category_profit = df.groupby("Category")["Profit"].sum()

print("Category Wise Profit:")
print(category_profit)

category_profit.plot(kind="bar", color="orange")
plt.title("Profit by Category")
plt.xlabel("Category")
plt.ylabel("Total Profit")
plt.show()
# Top 10 Best Selling Products

top_products = df.groupby("Product Name")["Sales"].sum().nlargest(10)

print("Top 10 Best Selling Products:")
print(top_products)

top_products.plot(kind="bar", color="purple")
plt.title("Top 10 Best Selling Products")
plt.xlabel("Product Name")
plt.ylabel("Total Sales")
plt.xticks(rotation=45, ha="right")
plt.tight_layout()
plt.show()
