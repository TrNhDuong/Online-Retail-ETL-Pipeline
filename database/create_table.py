from sqlalchemy import (
    Table, Column, String, Integer, Float, DateTime,
    MetaData, PrimaryKeyConstraint, CheckConstraint
)

staging_metadata = MetaData(schema="staging")

staging_retail = Table(
    "retail",
    staging_metadata,
    Column("InvoiceNo", String, nullable=False),
    Column("StockCode", String, nullable=False),
    Column("Description", String, nullable=True),
    Column("Quantity", Integer, nullable=False),
    Column("InvoiceDate", DateTime, nullable=False),
    Column("UnitPrice", Float, nullable=False),
    Column("CustomerID", Integer, nullable=True),
    Column("Country", String, nullable=False),
    Column("Processed_at", DateTime, nullable=False),
    PrimaryKeyConstraint("InvoiceNo", "StockCode", name="pk_online_retail_stg"),

    CheckConstraint(
        "Quantity > 0",
        name="ck_stg_retail_quantity_positive"
    ),

    CheckConstraint(
        "UnitPrice > 0",
        name="ck_stg_retail_unitprice_positive"
    ),
)

warehouse_metadata = MetaData(schema="warehouse")

warehouse_retail = Table(
    "retail",
    warehouse_metadata,
    Column("InvoiceNo", String, nullable=False),
    Column("StockCode", String, nullable=False),
    Column("Description", String, nullable=True),
    Column("Quantity", Integer, nullable=False),
    Column("InvoiceDate", DateTime, nullable=False),
    Column("UnitPrice", Float, nullable=False),
    Column("CustomerID", Integer, nullable=True),
    Column("Country", String, nullable=False),
    Column("Processed_at", DateTime, nullable=False),
    Column("TotalMoney", Float, nullable=False),
    PrimaryKeyConstraint("InvoiceNo", "StockCode", name="pk_online_retail_stg")
)
