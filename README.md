# Online Retail ETL Pipeline

![Python](https://img.shields.io/badge/Python-3.8%2B-blue)
![Status](https://img.shields.io/badge/Status-Active-success)
![Type](https://img.shields.io/badge/Type-ETL%20Pipeline-orange)

## 📖 Project Overview

This project implements a modular **ETL (Extract, Transform, Load)** pipeline designed to process the **Online Retail** dataset. The system ingests raw transaction data from Excel files, performs data cleaning and staging transformations, and loads the structured data into a relational database (PostgreSQL/MySQL) for downstream analytics.

The architecture follows separation-of-concerns principles, isolating configuration, extraction logic, transformation rules, and database interaction.

## 📂 Project Structure

```text
    ├── config/
    │   └── config.yaml          # Configuration for DB credentials and file paths
    ├── data/
    │   └── Online Retail.xlsx   # Raw source data
    ├── database/
    │   ├── create_table.py      # DDL scripts to initialize database schema
    │   └── run.py               # Standalone database execution script
    ├── etl/
    │   ├── extract_source.py    # Logic to ingest data from Excel
    │   ├── transform_raw.py     # Initial data cleaning (Type casting, Null handling)
    │   ├── transform_staging.py # Business logic and normalization for staging
    │   └── pipeline.py          # Orchestrator handling the ETL flow
    ├── loader/                  # Module responsible for loading data into the DB
    ├── logs/                    # Execution logs
    ├── utilis/                  # Helper utilities (Note: Standardize to 'utils' recommended)
    │   └── load_config.py       # YAML configuration loader
    ├── .gitignore               # Git ignore rules
    └── main.py                  # Application entry point
```


## 🔄 Workflow Details

### Extract
    - `extract_source.py` reads `.xlsx` files using Pandas/OpenPyxl.
    - Data is loaded into memory as a raw DataFrame.
    - No validation or transformation is applied at this stage.

### Transform (Raw → Staging)
    Handled in `transform_raw.py`:
    - Type casting and schema alignment
    - Handling missing values (e.g. `CustomerID`)
    - Removing duplicates
    - Basic data validation

### Transform (Staging → Warehouse)
    Handled in `transform_staging.py`:
    - Applying business logic
    - Filtering invalid transactions (e.g. negative quantity or price)
    - Computing derived metrics (e.g. `TotalMoney`)
    - Preparing analytics-ready data

### Load
    - Data is loaded into the database using the `loader` module
    - All inserts are **transactional**
    - Success → commit
    - Failure → rollback and raise exception

---

## 🛠️ Tech Stack

    - Language: Python
    - Data Processing: Pandas
    - Database: SQLAlchemy (Core), PostgreSQL
    - Configuration: PyYAML
    - Logging: Python logging module

---

## 🚀 Usage

### Initialize Database

Create schemas and tables before running the ETL pipeline:

```bash
python database/run.py
```

Run the ETL pipeline
```bash
python main.py
```