import pandas as pd
from logs.logger import setup_logger
from datetime import datetime, timezone


logger = setup_logger(__name__)

def extract_source(source_path) -> pd.DataFrame:
    df = pd.read_excel(source_path)
    df['ingested_at'] = datetime.now(timezone.utc)
    logger.info('Extracting file %s', source_path)
    return df