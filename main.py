import pandas as pd
import matplotlib.pyplot as plt

# ==========================================
# LOAD DATA
# ==========================================

df = pd.read_csv("Superstore.csv", encoding="UTF-8")

# ==========================================
# EDA (Exploratory Data Analysis)
# ==========================================

print("\n" + "=" * 50)
print("DATASET INFORMATION")
print("=" * 50)

df.info()

print("\n" + "=" * 50)
print("MISSING VALUES")
print("=" * 50)

print(df.isnull().sum())

print("\n" + "=" * 50)
print("STATISTICAL SUMMARY")
print("=" * 50)

print(df.describe())

# ==========================================
# KPI ANALYSIS
# ==========================================

print("\n" + "=" * 50)
print("KEY PERFORMANCE INDICATORS")
print("=" * 50)

print("Total Sales:", df["Sales"].sum())
print("Total Profit:", df["Profit"].sum())
print("Total Quantity:", df["Quantity"].sum())
print("Total Orders:", df["Order ID"].nunique())
print("Total Customers:", df["Customer ID"].nunique())

# ==========================================
# CATEGORY ANALYSIS
# ==========================================

print("\n" + "=" * 50)
print("SALES BY CATEGORY")
print("=" * 50)

print(df.groupby("Category")["Sales"].sum())

print("\n" + "=" * 50)
print("PROFIT BY CATEGORY")
print("=" * 50)

print(df.groupby("Category")["Profit"].sum())

# ==========================================
# REGION ANALYSIS
# ==========================================

print("\n" + "=" * 50)
print("SALES BY REGION")
print("=" * 50)

print(df.groupby("Region")["Sales"].sum())

print("\n" + "=" * 50)
print("PROFIT BY REGION")
print("=" * 50)

print(df.groupby("Region")["Profit"].sum())

# ==========================================
# TOP PRODUCTS
# ==========================================

print("\n" + "=" * 50)
print("TOP 10 PRODUCTS BY SALES")
print("=" * 50)

print(
    df.groupby("Product Name")["Sales"]
      .sum()
      .sort_values(ascending=False)
      .head(10)
)

print("\n" + "=" * 50)
print("TOP 10 PRODUCTS BY PROFIT")
print("=" * 50)

print(
    df.groupby("Product Name")["Profit"]
      .sum()
      .sort_values(ascending=False)
      .head(10)
)

# ==========================================
# TOP CUSTOMERS
# ==========================================

print("\n" + "=" * 50)
print("TOP 10 CUSTOMERS BY SALES")
print("=" * 50)

print(
    df.groupby("Customer Name")["Sales"]
      .sum()
      .sort_values(ascending=False)
      .head(10)
)

# ==========================================
# MONTHLY SALES TREND
# ==========================================

df["Order Date"] = pd.to_datetime(df["Order Date"])

df["Month"] = df["Order Date"].dt.to_period("M")

print("\n" + "=" * 50)
print("MONTHLY SALES TREND")
print("=" * 50)

print(
    df.groupby("Month")["Sales"]
      .sum()
)

# ==========================================
# LOSS MAKING PRODUCTS
# ==========================================

print("\n" + "=" * 50)
print("TOP 10 LOSS MAKING PRODUCTS")
print("=" * 50)

print(
    df.groupby("Product Name")["Profit"]
      .sum()
      .sort_values()
      .head(10)
)

# ==========================================
# DISCOUNT IMPACT ANALYSIS
# ==========================================

print("\n" + "=" * 50)
print("AVERAGE PROFIT BY DISCOUNT")
print("=" * 50)

print(
    df.groupby("Discount")["Profit"]
      .mean()
      .sort_index()
)

# ==========================================
# CATEGORY SUMMARY EXPORT
# ==========================================

summary = (
    df.groupby("Category")
      .agg({
          "Sales": "sum",
          "Profit": "sum",
          "Quantity": "sum"
      })
)

summary.to_csv("category_summary.csv")

print("\ncategory_summary.csv created successfully!")

# ==========================================
# VISUALIZATION 1
# SALES BY CATEGORY
# ==========================================

sales_by_category = (
    df.groupby("Category")["Sales"]
      .sum()
)

sales_by_category.plot(kind="bar")

plt.title("Sales by Category")
plt.xlabel("Category")
plt.ylabel("Sales")

plt.tight_layout()
plt.show()

# ==========================================
# VISUALIZATION 2
# PROFIT BY REGION
# ==========================================

profit_by_region = (
    df.groupby("Region")["Profit"]
      .sum()
)

profit_by_region.plot(kind="bar")

plt.title("Profit by Region")
plt.xlabel("Region")
plt.ylabel("Profit")

plt.tight_layout()
plt.show()

print("\nAnalysis Completed Successfully!")