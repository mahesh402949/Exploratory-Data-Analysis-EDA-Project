"""
Sales Exploratory Data Analysis (EDA) - Code Only

How to run:
    python3 sales_eda_code.py

Optional:
    Put your own CSV file named `sales_data.csv` in the same folder.
    If no CSV is found, this script generates a sample sales dataset automatically.

Outputs:
    - eda_outputs/cleaned_sales_data.csv
    - eda_outputs/statistical_summary.csv
    - eda_outputs/correlation_matrix.csv
    - eda_outputs/*.png charts
"""

import os
from pathlib import Path

import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns


# -----------------------------
# 1. Setup
# -----------------------------
BASE_DIR = Path(__file__).resolve().parent
INPUT_FILE = BASE_DIR / "sales_data.csv"
OUTPUT_DIR = BASE_DIR / "eda_outputs"
OUTPUT_DIR.mkdir(exist_ok=True)

sns.set_theme(style="whitegrid")
plt.rcParams["figure.figsize"] = (10, 6)
plt.rcParams["axes.titlesize"] = 14
plt.rcParams["axes.titleweight"] = "bold"


# -----------------------------
# 2. Generate sample data if no file exists
# -----------------------------
def generate_sample_sales_data(rows=1000, seed=42):
    np.random.seed(seed)

    categories = ["Technology", "Furniture", "Office Supplies"]
    regions = ["North", "South", "East", "West"]
    segments = ["Consumer", "Corporate", "Home Office"]
    products = {
        "Technology": ["Laptop", "Phone", "Printer", "Headphones"],
        "Furniture": ["Chair", "Table", "Bookcase", "Sofa"],
        "Office Supplies": ["Paper", "Pen", "Binder", "Envelope"],
    }

    data = []

    for i in range(rows):
        category = np.random.choice(categories, p=[0.40, 0.30, 0.30])
        product = np.random.choice(products[category])
        region = np.random.choice(regions)
        segment = np.random.choice(segments, p=[0.55, 0.30, 0.15])

        order_date = pd.Timestamp("2023-01-01") + pd.to_timedelta(
            np.random.randint(0, 730), unit="D"
        )

        quantity = np.random.randint(1, 8)

        if category == "Technology":
            unit_price = np.random.randint(8000, 90000)
            base_margin = 0.22
        elif category == "Furniture":
            unit_price = np.random.randint(3000, 45000)
            base_margin = 0.16
        else:
            unit_price = np.random.randint(100, 5000)
            base_margin = 0.35

        discount = np.round(np.random.choice(
            [0.00, 0.05, 0.10, 0.15, 0.20, 0.30],
            p=[0.20, 0.25, 0.25, 0.15, 0.10, 0.05]
        ), 2)

        sales = unit_price * quantity * (1 - discount)

        shipping_cost = sales * np.random.uniform(0.02, 0.08)
        profit = sales * (base_margin - discount * 0.65) - shipping_cost

        data.append({
            "Order_ID": f"ORD-{i + 1:04d}",
            "Order_Date": order_date,
            "Region": region,
            "Segment": segment,
            "Product_Category": category,
            "Product_Name": product,
            "Quantity": quantity,
            "Unit_Price": round(unit_price, 2),
            "Discount": discount,
            "Sales": round(sales, 2),
            "Shipping_Cost": round(shipping_cost, 2),
            "Profit": round(profit, 2),
        })

    return pd.DataFrame(data)


# -----------------------------
# 3. Load data
# -----------------------------
if INPUT_FILE.exists():
    df = pd.read_csv(INPUT_FILE)
    print(f"Loaded dataset: {INPUT_FILE}")
else:
    df = generate_sample_sales_data()
    print("No sales_data.csv found. Generated sample sales dataset.")


# -----------------------------
# 4. Standardize column names
# -----------------------------
df.columns = (
    df.columns
    .str.strip()
    .str.replace(" ", "_", regex=False)
    .str.replace("-", "_", regex=False)
)


# -----------------------------
# 5. Basic data understanding
# -----------------------------
print("\n========== DATA PREVIEW ==========")
print(df.head())

print("\n========== DATA SHAPE ==========")
print(f"Rows: {df.shape[0]}")
print(f"Columns: {df.shape[1]}")

print("\n========== DATA INFO ==========")
print(df.info())

print("\n========== MISSING VALUES ==========")
print(df.isnull().sum())

print("\n========== DUPLICATES ==========")
print("Duplicate rows:", df.duplicated().sum())


# -----------------------------
# 6. Data cleaning
# -----------------------------
df = df.drop_duplicates()

if "Order_Date" in df.columns:
    df["Order_Date"] = pd.to_datetime(df["Order_Date"], errors="coerce")

numeric_columns = df.select_dtypes(include=["number"]).columns
categorical_columns = df.select_dtypes(include=["object"]).columns

for col in numeric_columns:
    df[col] = df[col].fillna(df[col].median())

for col in categorical_columns:
    df[col] = df[col].fillna(df[col].mode()[0])

if "Order_Date" in df.columns:
    df = df.dropna(subset=["Order_Date"])


# -----------------------------
# 7. Feature engineering
# -----------------------------
if "Order_Date" in df.columns:
    df["Year"] = df["Order_Date"].dt.year
    df["Month"] = df["Order_Date"].dt.month
    df["Month_Name"] = df["Order_Date"].dt.month_name()
    df["Year_Month"] = df["Order_Date"].dt.to_period("M").astype(str)

if "Sales" in df.columns and "Profit" in df.columns:
    df["Profit_Margin"] = np.where(df["Sales"] != 0, df["Profit"] / df["Sales"], 0)

if "Discount" in df.columns:
    df["Discount_Band"] = pd.cut(
        df["Discount"],
        bins=[-0.01, 0.05, 0.15, 0.25, 1.00],
        labels=["Low", "Medium", "High", "Very High"]
    )


# -----------------------------
# 8. Statistical summaries
# -----------------------------
print("\n========== STATISTICAL SUMMARY ==========")
summary = df.describe(include="all")
print(summary)
summary.to_csv(OUTPUT_DIR / "statistical_summary.csv")

print("\n========== NUMERIC CORRELATION MATRIX ==========")
numeric_df = df.select_dtypes(include=["number"])
correlation_matrix = numeric_df.corr()
print(correlation_matrix)
correlation_matrix.to_csv(OUTPUT_DIR / "correlation_matrix.csv")


# -----------------------------
# 9. KPI summary
# -----------------------------
print("\n========== KPI SUMMARY ==========")

if "Sales" in df.columns:
    print("Total Sales:", round(df["Sales"].sum(), 2))
    print("Average Sales per Order:", round(df["Sales"].mean(), 2))

if "Profit" in df.columns:
    print("Total Profit:", round(df["Profit"].sum(), 2))
    print("Average Profit per Order:", round(df["Profit"].mean(), 2))

if "Quantity" in df.columns:
    print("Total Quantity Sold:", int(df["Quantity"].sum()))

if "Profit_Margin" in df.columns:
    print("Average Profit Margin:", round(df["Profit_Margin"].mean() * 100, 2), "%")


# -----------------------------
# 10. Grouped analysis
# -----------------------------
def grouped_summary(group_col):
    if group_col in df.columns and "Sales" in df.columns and "Profit" in df.columns:
        result = (
            df.groupby(group_col, observed=True)
            .agg(
                Orders=("Order_ID", "count") if "Order_ID" in df.columns else ("Sales", "count"),
                Total_Sales=("Sales", "sum"),
                Total_Profit=("Profit", "sum"),
                Avg_Sales=("Sales", "mean"),
                Avg_Profit=("Profit", "mean"),
            )
            .sort_values("Total_Sales", ascending=False)
        )
        print(f"\n========== SUMMARY BY {group_col.upper()} ==========")
        print(result)
        result.to_csv(OUTPUT_DIR / f"summary_by_{group_col.lower()}.csv")
        return result
    return None

category_summary = grouped_summary("Product_Category")
region_summary = grouped_summary("Region")
segment_summary = grouped_summary("Segment")
discount_summary = grouped_summary("Discount_Band")


# -----------------------------
# 11. Visualizations
# -----------------------------
def save_chart(filename):
    plt.tight_layout()
    plt.savefig(OUTPUT_DIR / filename, dpi=150)
    plt.close()


# Chart 1: Monthly sales trend
if "Year_Month" in df.columns and "Sales" in df.columns:
    monthly_sales = df.groupby("Year_Month")["Sales"].sum()
    plt.figure(figsize=(14, 6))
    monthly_sales.plot(kind="line", marker="o", color="teal")
    plt.title("Monthly Sales Trend")
    plt.xlabel("Month")
    plt.ylabel("Total Sales")
    plt.xticks(rotation=45)
    save_chart("01_monthly_sales_trend.png")


# Chart 2: Sales by product category
if category_summary is not None:
    plt.figure()
    category_summary["Total_Sales"].plot(kind="bar", color="steelblue")
    plt.title("Sales by Product Category")
    plt.xlabel("Product Category")
    plt.ylabel("Total Sales")
    plt.xticks(rotation=45)
    save_chart("02_sales_by_category.png")


# Chart 3: Profit by product category
if category_summary is not None:
    plt.figure()
    category_summary["Total_Profit"].plot(kind="bar", color="seagreen")
    plt.title("Profit by Product Category")
    plt.xlabel("Product Category")
    plt.ylabel("Total Profit")
    plt.xticks(rotation=45)
    save_chart("03_profit_by_category.png")


# Chart 4: Sales by region
if region_summary is not None:
    plt.figure()
    region_summary["Total_Sales"].plot(kind="bar", color="orange")
    plt.title("Sales by Region")
    plt.xlabel("Region")
    plt.ylabel("Total Sales")
    plt.xticks(rotation=45)
    save_chart("04_sales_by_region.png")


# Chart 5: Correlation heatmap
if len(numeric_df.columns) > 1:
    plt.figure(figsize=(9, 7))
    sns.heatmap(correlation_matrix, annot=True, cmap="coolwarm", fmt=".2f")
    plt.title("Correlation Heatmap")
    save_chart("05_correlation_heatmap.png")


# Chart 6: Discount vs profit
if "Discount" in df.columns and "Profit" in df.columns:
    plt.figure()
    sns.scatterplot(data=df, x="Discount", y="Profit", hue="Product_Category" if "Product_Category" in df.columns else None)
    plt.title("Discount vs Profit")
    plt.xlabel("Discount")
    plt.ylabel("Profit")
    save_chart("06_discount_vs_profit.png")


# Chart 7: Sales distribution
if "Sales" in df.columns:
    plt.figure()
    sns.histplot(df["Sales"], bins=30, kde=True, color="purple")
    plt.title("Sales Distribution")
    plt.xlabel("Sales")
    plt.ylabel("Frequency")
    save_chart("07_sales_distribution.png")


# Chart 8: Profit margin by category
if "Product_Category" in df.columns and "Profit_Margin" in df.columns:
    plt.figure()
    sns.boxplot(data=df, x="Product_Category", y="Profit_Margin")
    plt.title("Profit Margin by Product Category")
    plt.xlabel("Product Category")
    plt.ylabel("Profit Margin")
    plt.xticks(rotation=45)
    save_chart("08_profit_margin_by_category.png")


# -----------------------------
# 12. Key influencing factors
# -----------------------------
print("\n========== KEY INFLUENCING FACTORS ==========")

if "Profit" in correlation_matrix.columns:
    profit_corr = correlation_matrix["Profit"].drop("Profit").sort_values(key=abs, ascending=False)
    print("Variables most correlated with Profit:")
    print(profit_corr)
    profit_corr.to_csv(OUTPUT_DIR / "profit_correlations.csv")

if "Sales" in correlation_matrix.columns:
    sales_corr = correlation_matrix["Sales"].drop("Sales").sort_values(key=abs, ascending=False)
    print("\nVariables most correlated with Sales:")
    print(sales_corr)
    sales_corr.to_csv(OUTPUT_DIR / "sales_correlations.csv")


# -----------------------------
# 13. Auto-generated insights
# -----------------------------
print("\n========== INSIGHTS ==========")

if category_summary is not None:
    top_sales_category = category_summary["Total_Sales"].idxmax()
    top_profit_category = category_summary["Total_Profit"].idxmax()
    print(f"1. Highest sales category: {top_sales_category}")
    print(f"2. Highest profit category: {top_profit_category}")

if region_summary is not None:
    top_region = region_summary["Total_Sales"].idxmax()
    print(f"3. Best performing region by sales: {top_region}")

if "Discount" in df.columns and "Profit" in df.columns:
    discount_profit_corr = df[["Discount", "Profit"]].corr().iloc[0, 1]
    print(f"4. Correlation between discount and profit: {discount_profit_corr:.2f}")
    if discount_profit_corr < 0:
        print("   Higher discounts are generally associated with lower profit.")
    else:
        print("   Discounts do not show a negative relationship with profit in this dataset.")

if "Year_Month" in df.columns and "Sales" in df.columns:
    best_month = df.groupby("Year_Month")["Sales"].sum().idxmax()
    print(f"5. Month with highest sales: {best_month}")


# -----------------------------
# 14. Save cleaned dataset
# -----------------------------
df.to_csv(OUTPUT_DIR / "cleaned_sales_data.csv", index=False)

print("\nEDA completed successfully.")
print(f"All outputs saved in: {OUTPUT_DIR}")
