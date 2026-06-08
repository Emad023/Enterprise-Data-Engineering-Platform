import pandas as pd
from pathlib import Path

Path("data/silver").mkdir(parents=True, exist_ok=True)

retail = pd.read_parquet(
    "data/bronze/online_retail.parquet"
)

# Remove duplicates
retail = retail.drop_duplicates()

# Remove cancelled invoices
retail = retail[
    ~retail["InvoiceNo"].str.startswith("C")
]

# Remove invalid quantities
retail = retail[
    retail["Quantity"] > 0
]

# Remove invalid prices
retail = retail[
    retail["UnitPrice"] > 0
]

# Revenue column
retail["Revenue"] = (
    retail["Quantity"] *
    retail["UnitPrice"]
)

# Standardize columns
retail.columns = (
    retail.columns
    .str.lower()
)

retail.to_parquet(
    "data/silver/online_retail.parquet",
    index=False
)

superstore = pd.read_parquet(
    "data/bronze/superstore.parquet"
)

# Dates
superstore["Order Date"] = pd.to_datetime(
    superstore["Order Date"]
)

superstore["Ship Date"] = pd.to_datetime(
    superstore["Ship Date"]
)

# Shipping days
superstore["shipping_days"] = (
    superstore["Ship Date"] -
    superstore["Order Date"]
).dt.days

# Profit margin
superstore["profit_margin"] = (
    superstore["Profit"] /
    superstore["Sales"]
)

# Standardize columns
superstore.columns = (
    superstore.columns
    .str.lower()
    .str.replace(" ", "_")
)

superstore.to_parquet(
    "data/silver/superstore.parquet",
    index=False
)

print("Retail Silver Rows:", len(retail))
print("Superstore Silver Rows:", len(superstore))

print("Silver Layer Created Successfully")