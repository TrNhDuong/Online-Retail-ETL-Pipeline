from logs.logger import setup_logger
import pandas as pd
from datetime import datetime, timezone

logger = setup_logger(__name__)

def transform_staging(df: pd.DataFrame, config) -> pd.DataFrame:
    df = df.copy()
    df['TotalMoney'] = df['UnitPrice'] * df['Quantity']
    df['processed_at'] = datetime.now(timezone.utc)
    
    return df


