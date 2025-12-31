import yaml
from logs.logger import setup_logger

logger = setup_logger(__name__)

def load_config(path="config/config.yaml"):
    try:
        with open(path, "r") as f:
            config = yaml.safe_load(f)
        return config
    except FileNotFoundError:
        logger.critical(f"Không tìm thấy file config tại: {path}")
        exit(1)