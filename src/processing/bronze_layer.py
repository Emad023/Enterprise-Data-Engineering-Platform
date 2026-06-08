import pandas as pd
from pathlib import Path

Path("data/bronze").mkdir(parents=True, exist_ok=True)

retail = pd.read_excel(
    "data/raw/Online Retail.xlsx"
)

# Fix mixed-type columns
retail["InvoiceNo"] = retail["InvoiceNo"].astype(str)
retail["StockCode"] = retail["StockCode"].astype(str)
retail["CustomerID"] = retail["CustomerID"].astype(str)
retail["Description"] = retail["Description"].fillna("").astype(str)

retail.to_parquet(
    "data/bronze/online_retail.parquet",
    index=False
)

superstore = pd.read_csv(
    "data/raw/Sample - Superstore.csv",
    encoding="latin1"
)

superstore.to_parquet(
    "data/bronze/superstore.parquet",
    index=False
)

print("Bronze Layer Created Successfully")