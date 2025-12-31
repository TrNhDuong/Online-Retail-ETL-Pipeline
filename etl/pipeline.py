from etl.extract_source import extract_source
from etl.transform_raw import transform_raw
from etl.transform_staging import transform_staging
from logs.logger import setup_logger
from loader.load_data import LoadDataToDatabase

logger = setup_logger(__name__)

def run_pipeline(config):
    logger.info('Start pipeline')
    loader = LoadDataToDatabase.get_instance()

    try:
        # --- BƯỚC 1: EXTRACT ---
        source_path = config['database']['source_path']
        logger.info(f"Reading data from: {source_path}")
        data_raw = extract_source(source_path=source_path)

        # --- Bước 2: LOAD TO RAW SCHEMA ---
        logger.info('Load data to raw schema')
        loader.load_raw(table_name='raw_df', df=data_raw)

        # --- BƯỚC 3: TRANSFORM RAW ---
        logger.info("Preprocessing data...")        
        data_staging = transform_raw(data_raw, config=config)
        
        # --- BƯỚC 4: LOAD TO STAGING ---
        logger.info(f"Load data to staging...")
        loader.load_staging(table_name='staging_df', df=data_staging)

        # --- Bước 5: TRANSFORM STAGING TO WAREHOUSE ---
        logger.info('Transform staging data to warehouse data')
        data_warehouse = transform_staging(df=data_staging, config=config)
        
        # --- Bước 6: LOAD TO WAREHOUSE
        loader.load_warehouse(table_name='warehouse', df=data_warehouse)

        logger.info('Complete pipeline successfully')

    except KeyError as e:
        # Lỗi này thường do file config.yaml thiếu key
        logger.error(f"Lỗi cấu hình: Thiếu key {e} trong file config.yaml")
        raise e # Ném lỗi ra ngoài để main.py biết mà dừng

    except FileNotFoundError as e:
        # Lỗi không tìm thấy file Excel
        logger.error(f"Không tìm thấy file nguồn: {e}")
        raise e

    except Exception as e:
        # Bắt tất cả các lỗi còn lại (DB connection, Logic code, v.v.)
        logger.error("Pipeline gặp lỗi nghiêm trọng (Critical Error):")
        logger.error(e, exc_info=True) # exc_info=True để in ra Traceback (dòng nào bị lỗi)
        raise e # BẮT BUỘC PHẢI CÓ: Để main.py bắt được và exit code 1