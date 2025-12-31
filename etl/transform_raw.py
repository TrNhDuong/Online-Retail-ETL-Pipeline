from logs.logger import setup_logger
import pandas as pd
from datetime import datetime, timezone

logger = setup_logger(__name__)

def transform_raw(df: pd.DataFrame, config) -> pd.DataFrame:
    logger.info('Starting transform data')

    df = df.copy()

    # Drop row if customerID is null
    df = df.dropna(subset=config['data_handling']['value_constraint']['not_null'])

    # Drop row if positive col have negative value
    for col in config['data_handling']['value_constraint']['positive']:
        df = df[df[col] > 0]

    df['processed_at'] = datetime.now(timezone.utc)

    logger.info('Finishing transform data')

    return df



