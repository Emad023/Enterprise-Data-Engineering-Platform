# Enterprise Data Engineering Platform

![Python](https://img.shields.io/badge/Python-3.14-blue)
![PostgreSQL](https://img.shields.io/badge/PostgreSQL-Data%20Warehouse-blue)
![PowerBI](https://img.shields.io/badge/PowerBI-Dashboard-yellow)
![Parquet](https://img.shields.io/badge/Parquet-Data%20Lake-green)
![DataEngineering](https://img.shields.io/badge/Data-Engineering-orange)

## End-to-End Enterprise Data Engineering & Analytics Platform

---

# Overview

The Enterprise Data Engineering Platform is a production-style analytics system that transforms raw retail transaction data into business-ready insights through a modern Medallion Architecture.

This project demonstrates:

* Data Lake Architecture
* ETL Pipeline Development
* Data Warehousing
* Star Schema Modeling
* Data Quality Engineering
* Business Intelligence
* Dashboard Development
* Production-Oriented Data Engineering

The platform processes over **500,000 retail transactions**, builds a dimensional data warehouse, and delivers executive-level analytics through Power BI dashboards.

---

# Business Problem

Retail companies generate massive amounts of transactional data daily.

Raw transactional data often contains:

* Missing values
* Duplicate records
* Inconsistent formats
* Poor analytical usability

Business stakeholders require:

* Revenue monitoring
* Customer intelligence
* Product analytics
* Geographic performance tracking

The objective of this platform is to transform raw retail data into a centralized analytics solution.

---

# Key Features

## Data Lake Architecture

Implemented Medallion Architecture:

```text
Raw Layer
    ↓
Bronze Layer
    ↓
Silver Layer
    ↓
Gold Layer
```

Each layer progressively improves data quality and analytical value.

---

## Bronze Layer

Raw datasets converted into optimized Parquet format.

Features:

* Data ingestion
* Format standardization
* Efficient storage

---

## Silver Layer

Data cleansing and validation.

Includes:

* Duplicate removal
* Missing value handling
* Data type standardization
* Revenue calculations

---

## Gold Layer

Business-ready analytical datasets.

Generated datasets:

* Monthly Revenue
* Top Customers
* Country Revenue
* Product Performance
* Regional Sales
* Profit Analysis
* Shipping Performance

---

## Enterprise Data Warehouse

Built using PostgreSQL.

### Dimension Tables

* dim_customer
* dim_product
* dim_date

### Fact Table

* fact_sales

Implemented using Star Schema design.

---

## Business Intelligence Dashboard

Built in Power BI.

Dashboard Pages:

* Executive Overview
* Customer Intelligence
* Product Intelligence
* Geographic Analytics

---

# System Architecture

```text
                  Online Retail Dataset
                            │
                            ▼
┌────────────────────────────────────┐
│            Raw Layer               │
└────────────────────────────────────┘
                    │
                    ▼
┌────────────────────────────────────┐
│          Bronze Layer              │
│      (Parquet Conversion)          │
└────────────────────────────────────┘
                    │
                    ▼
┌────────────────────────────────────┐
│          Silver Layer              │
│      Data Cleaning & Quality       │
└────────────────────────────────────┘
                    │
                    ▼
┌────────────────────────────────────┐
│           Gold Layer               │
│    Business Aggregation Tables     │
└────────────────────────────────────┘
                    │
                    ▼
┌────────────────────────────────────┐
│      PostgreSQL Warehouse          │
│         Star Schema Model          │
└────────────────────────────────────┘
                    │
                    ▼
┌────────────────────────────────────┐
│         Power BI Dashboard         │
└────────────────────────────────────┘
```

---

# Dashboard Pages

## Executive Overview

![Executive Overview](dashboard/assets/Overview_page.png)

---

## Customer Intelligence

![Customer Intelligence](dashboard/assets/Customer_page.png)

---

## Product Intelligence

![Product Intelligence](dashboard/assets/Products_page.png)

---

## Geographic Analytics

![Geographic Analytics](dashboard/assets/Geographic_page.png)

---

# Data Warehouse Design

## Star Schema

```text
               dim_customer
                     │
                     │
dim_product ── fact_sales ── dim_date
```

Fact table stores:

* Revenue
* Quantity
* Unit Price

Dimension tables provide analytical context.

---

# Key Metrics

| Metric                 | Value   |
| ---------------------- | ------- |
| Retail Transactions    | 524,878 |
| Customers              | 4,338   |
| Products               | 3,922   |
| Warehouse Fact Records | 392,692 |
| Countries              | 38+     |

---

# Tech Stack

| Category        | Technology |
| --------------- | ---------- |
| Language        | Python     |
| Data Processing | Pandas     |
| Data Storage    | Parquet    |
| Database        | PostgreSQL |
| ORM             | SQLAlchemy |
| Visualization   | Power BI   |
| Version Control | Git        |
| Repository      | GitHub     |

---

# Project Structure

```text
Enterprise-Data-Engineering-Platform
│
├── data
│   ├── raw
│   ├── bronze
│   ├── silver
│   └── gold
│
├── src
│   ├── processing
│   │   ├── bronze_layer.py
│   │   ├── silver_layer.py
│   │   └── gold_layer.py
│   │
│   └── warehouse
│       └── load_warehouse.py
│
├── dashboard
│   ├── pages
│   ├── assets
│
│
├── sql
│
├── notebooks
│
├── .gitignore
│
├── requirements.txt
│
└── README.md
```

---

# How To Run

## Bronze Layer

```bash
python src/processing/bronze_layer.py
```

## Silver Layer

```bash
python src/processing/silver_layer.py
```

## Gold Layer

```bash
python src/processing/gold_layer.py
```

## Warehouse Loading

```bash
python src/warehouse/load_warehouse.py
```

---

# Production Engineering Features

This project demonstrates:

* Data Lake Architecture
* ETL Development
* Medallion Architecture
* Data Warehousing
* Star Schema Modeling
* Data Quality Engineering
* Business Intelligence
* Analytics Engineering
* Enterprise Reporting

---

# Future Enhancements

## Apache Airflow

Automated pipeline orchestration.

## Docker

Containerized deployment.

## AWS Cloud Migration

* Amazon S3 Data Lake
* PostgreSQL RDS
* EC2 Deployment

## dbt Integration

Analytics engineering and transformation management.

## Data Quality Monitoring

Great Expectations integration.

---

# Why This Project Stands Out

Unlike beginner dashboard projects, this platform demonstrates:

* End-to-End Data Engineering
* Warehouse Design
* Medallion Architecture
* Large-Scale Data Processing
* Enterprise Analytics
* Business Intelligence Reporting

This project closely resembles modern enterprise data platforms used by retail, e-commerce, and analytics organizations.
