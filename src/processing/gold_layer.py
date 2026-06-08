import pandas as pd
from pathlib import Path

# Create Gold directory
Path("data/gold").mkdir(parents=True, exist_ok=True)

# =====================================================
# ONLINE RETAIL GOLD TABLES
# =====================================================

retail = pd.read_parquet(
    "data/silver/online_retail.parquet"
)

retail["invoicedate"] = pd.to_datetime(
    retail["invoicedate"]
)

retail["month"] = (
    retail["invoicedate"]
    .dt.to_period("M")
    .astype(str)
)

# -----------------------------------------------------
# Monthly Revenue
# -----------------------------------------------------

monthly_revenue = (
    retail
    .groupby("month", as_index=False)
    .agg(
        total_revenue=("revenue", "sum")
    )
    .sort_values("month")
)

monthly_revenue.to_parquet(
    "data/gold/monthly_revenue.parquet",
    index=False
)

# -----------------------------------------------------
# Top Customers
# -----------------------------------------------------

top_customers = (
    retail
    .groupby("customerid", as_index=False)
    .agg(
        total_revenue=("revenue", "sum"),
        total_orders=("invoiceno", "nunique")
    )
    .sort_values(
        "total_revenue",
        ascending=False
    )
)

top_customers.to_parquet(
    "data/gold/top_customers.parquet",
    index=False
)

# -----------------------------------------------------
# Country Revenue
# -----------------------------------------------------

country_revenue = (
    retail
    .groupby("country", as_index=False)
    .agg(
        total_revenue=("revenue", "sum"),
        total_orders=("invoiceno", "nunique")
    )
    .sort_values(
        "total_revenue",
        ascending=False
    )
)

country_revenue.to_parquet(
    "data/gold/country_revenue.parquet",
    index=False
)

# -----------------------------------------------------
# Product Performance
# -----------------------------------------------------

product_performance = (
    retail
    .groupby(
        ["stockcode", "description"],
        as_index=False
    )
    .agg(
        total_revenue=("revenue", "sum"),
        quantity_sold=("quantity", "sum")
    )
    .sort_values(
        "total_revenue",
        ascending=False
    )
)

product_performance.to_parquet(
    "data/gold/product_performance.parquet",
    index=False
)

# =====================================================
# SUPERSTORE GOLD TABLES
# =====================================================

superstore = pd.read_parquet(
    "data/silver/superstore.parquet"
)

# -----------------------------------------------------
# Regional Sales
# -----------------------------------------------------

regional_sales = (
    superstore
    .groupby("region", as_index=False)
    .agg(
        total_sales=("sales", "sum"),
        total_profit=("profit", "sum"),
        total_orders=("order_id", "nunique")
    )
    .sort_values(
        "total_sales",
        ascending=False
    )
)

regional_sales.to_parquet(
    "data/gold/regional_sales.parquet",
    index=False
)

# -----------------------------------------------------
# Category Performance
# -----------------------------------------------------

category_performance = (
    superstore
    .groupby(
        ["category", "sub-category"],
        as_index=False
    )
    .agg(
        total_sales=("sales", "sum"),
        total_profit=("profit", "sum"),
        total_quantity=("quantity", "sum")
    )
    .sort_values(
        "total_sales",
        ascending=False
    )
)

category_performance.to_parquet(
    "data/gold/category_performance.parquet",
    index=False
)

# -----------------------------------------------------
# Segment Profitability
# -----------------------------------------------------

profit_analysis = (
    superstore
    .groupby("segment", as_index=False)
    .agg(
        total_sales=("sales", "sum"),
        total_profit=("profit", "sum")
    )
)

profit_analysis["profit_margin"] = (
    profit_analysis["total_profit"]
    / profit_analysis["total_sales"]
)

profit_analysis.to_parquet(
    "data/gold/profit_analysis.parquet",
    index=False
)

# -----------------------------------------------------
# Shipping Analysis
# -----------------------------------------------------

shipping_analysis = (
    superstore
    .groupby("ship_mode", as_index=False)
    .agg(
        avg_shipping_days=(
            "shipping_days",
            "mean"
        ),
        total_orders=(
            "order_id",
            "nunique"
        )
    )
)

shipping_analysis.to_parquet(
    "data/gold/shipping_analysis.parquet",
    index=False
)

# =====================================================
# SUMMARY
# =====================================================

print("Gold Layer Created Successfully")

print("\nRetail Gold Tables:")
print("- monthly_revenue")
print("- top_customers")
print("- country_revenue")
print("- product_performance")

print("\nSuperstore Gold Tables:")
print("- regional_sales")
print("- category_performance")
print("- profit_analysis")
print("- shipping_analysis")