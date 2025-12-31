from sqlalchemy import create_engine, text
from etl.pipeline import run_pipeline
from logs.logger import setup_logger
from utilis.load_config import load_config
from loader.load_data import LoadDataToDatabase

logger = setup_logger(__name__)


def run():
    config = load_config()
    
    connection_str = config['database']['connect']
    
    engine = create_engine(connection_str)

    try:
        with engine.connect() as connection:
            connection.execute(text("SELECT 1"))
        logger.info("Connect to Database successfully.")
    except Exception as e:
        logger.critical(f"Cnnot connect to Database: {e}")
        return # Dừng hàm run, không chạy pipeline
    
    raw = config['database']['raw_schema']
    staging = config['database']['staging_schema']
    warehouse = config['database']['warehouse_schema']

    loader = LoadDataToDatabase(engine=engine, raw_schema= raw, staging_schema= staging, warehouse_schema= warehouse)

    if loader.get_instance() != None:
        logger.info('Datbase loader initilize successfully')
    else:
        logger.error('Database loader failed to initialize')

    try:
        run_pipeline(config=config)   
        # CHUYỂN LOG THÀNH CÔNG VÀO ĐÂY
        logger.info('Run pipeline successfully')

    except Exception as e:
        logger.error(f"Pipeline error: {e}")

    finally:
        logger.info('Cleaning up resources...')
        engine.dispose()

if __name__ == '__main__':
    run()