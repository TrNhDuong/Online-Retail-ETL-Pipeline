from database.create_table import warehouse_metadata, staging_metadata
from sqlalchemy import create_engine
from utilis.load_config import load_config

def run():
    config = load_config()
    engine = create_engine(config['database']['connect'])
    staging_metadata.create_all(engine)
    warehouse_metadata.create_all(engine)

if __name__ == '__main__':
    run()