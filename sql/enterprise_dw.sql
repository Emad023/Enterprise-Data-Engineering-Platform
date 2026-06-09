CREATE TABLE IF NOT EXISTS dim_customer (
    customer_id VARCHAR(50) PRIMARY KEY,
    country VARCHAR(100)
);

CREATE TABLE IF NOT EXISTS dim_product (
    stockcode VARCHAR(50) PRIMARY KEY,
    description TEXT
);

CREATE TABLE IF NOT EXISTS dim_date (
    date_id DATE PRIMARY KEY,
    year INTEGER,
    month INTEGER,
    quarter INTEGER
);

CREATE TABLE IF NOT EXISTS fact_sales (
    invoice_no VARCHAR(50),
    customer_id VARCHAR(50),
    stockcode VARCHAR(50),
    date_id DATE,

    quantity INTEGER,
    unitprice NUMERIC(10,2),
    revenue NUMERIC(12,2),

    FOREIGN KEY (customer_id)
        REFERENCES dim_customer(customer_id),

    FOREIGN KEY (stockcode)
        REFERENCES dim_product(stockcode),

    FOREIGN KEY (date_id)
        REFERENCES dim_date(date_id)
);

SELECT COUNT(*) FROM dim_customer;

SELECT COUNT(*) FROM dim_product;

SELECT COUNT(*) FROM dim_date;

SELECT COUNT(*) FROM fact_sales;

SELECT column_name, data_type
FROM information_schema.columns
WHERE table_name = 'fact_sales';