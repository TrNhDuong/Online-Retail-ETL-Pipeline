import pandas as pd
from sqlalchemy.exc import SQLAlchemyError


class LoadDataToDatabase:
    _instance = None
    _initialized = False

    def __new__(cls, *args, **kwargs):
        if cls._instance is None:
            cls._instance = super().__new__(cls)
        return cls._instance
    
    @classmethod
    def get_instance(cls):
        if cls._instance is None:
            raise RuntimeError("Loader not initialized")
        return cls._instance

    def __init__(self, engine, raw_schema, staging_schema, warehouse_schema):
        if self._initialized:
            return

        self.db_engine = engine
        self.raw_schema = raw_schema
        self.staging_schema = staging_schema
        self.warehouse_schema = warehouse_schema

        self._initialized = True

    def load_raw(self, table_name, df: pd.DataFrame):
        self._load(df, table_name, self.raw_schema)

    def load_staging(self, table_name, df: pd.DataFrame):
        self._load(df, table_name, self.staging_schema)

    def load_warehouse(self, table_name, df: pd.DataFrame):
        self._load(df, table_name, self.warehouse_schema)

    def _load(self, df, table_name, schema):
        with self.db_engine.begin() as connection:
            df.to_sql(
                name=table_name,
                con=connection,     # dùng connection, không dùng engine
                schema=schema,
                if_exists='append',
                index=False,
                chunksize=1000,
                method='multi'
            )
