import pandas as pd
from sqlalchemy import create_engine

# =====================================================
# DATABASE CONNECTION
# =====================================================

engine = create_engine(
    "postgresql+psycopg2://postgres:1234@localhost:5432/enterprise_dw"
)

# =====================================================
# LOAD SILVER DATA
# =====================================================

retail = pd.read_parquet(
    "data/silver/online_retail.parquet"
)

retail["invoicedate"] = pd.to_datetime(
    retail["invoicedate"]
)

print("Retail rows:", len(retail))
print("CustomerID dtype:", retail["customerid"].dtype)

# =====================================================
# DIM CUSTOMER
# =====================================================

dim_customer = (
    retail[
        ["customerid", "country"]
    ]
    .copy()
)

dim_customer = dim_customer.dropna(
    subset=["customerid"]
)

dim_customer = dim_customer[
    dim_customer["customerid"].astype(str).str.lower() != "nan"
]

# Keep only one row per customer
dim_customer = dim_customer.drop_duplicates(
    subset=["customerid"]
)

dim_customer = dim_customer.rename(
    columns={
        "customerid": "customer_id"
    }
)

print("Customers to load:", len(dim_customer))

dim_customer.to_sql(
    "dim_customer",
    engine,
    if_exists="append",
    index=False
)

print("dim_customer loaded")

# =====================================================
# DIM PRODUCT
# =====================================================

dim_product = (
    retail[
        ["stockcode", "description"]
    ]
    .copy()
)

dim_product = dim_product.drop_duplicates(
    subset=["stockcode"]
)

print(
    "Duplicate stockcodes:",
    dim_product["stockcode"].duplicated().sum()
)

print(
    "Products to load:",
    len(dim_product)
)

dim_product.to_sql(
    "dim_product",
    engine,
    if_exists="append",
    index=False
)

print("dim_product loaded")

# =====================================================
# DIM DATE
# =====================================================

dim_date = pd.DataFrame()

dim_date["date_id"] = (
    retail["invoicedate"].dt.date
)

dim_date = dim_date.drop_duplicates()

dim_date["year"] = pd.to_datetime(
    dim_date["date_id"]
).dt.year

dim_date["month"] = pd.to_datetime(
    dim_date["date_id"]
).dt.month

dim_date["quarter"] = pd.to_datetime(
    dim_date["date_id"]
).dt.quarter

dim_date.to_sql(
    "dim_date",
    engine,
    if_exists="append",
    index=False
)

print("dim_date loaded")

# =====================================================
# FACT SALES
# =====================================================

fact_sales = pd.DataFrame()

fact_sales["invoice_no"] = retail["invoiceno"]

fact_sales["customer_id"] = retail["customerid"]

fact_sales["stockcode"] = retail["stockcode"]

fact_sales["date_id"] = (
    retail["invoicedate"].dt.date
)

fact_sales["quantity"] = retail["quantity"]

fact_sales["unitprice"] = retail["unitprice"]

fact_sales["revenue"] = retail["revenue"]

# Remove actual nulls
fact_sales = fact_sales.dropna(
    subset=["customer_id"]
)

# Remove string "nan"
fact_sales = fact_sales[
    fact_sales["customer_id"].astype(str).str.lower() != "nan"
]

print("Fact rows to load:", len(fact_sales))

fact_sales.to_sql(
    "fact_sales",
    engine,
    if_exists="append",
    index=False
)

print("fact_sales loaded")

# =====================================================
# SUMMARY
# =====================================================

print("\nWarehouse Loading Completed Successfully")