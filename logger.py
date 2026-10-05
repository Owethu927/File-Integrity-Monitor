import logging
import config

def setup_logger():
    logger = logging.getLogger("FIM_SYSTEM")
    logger.setLevel(logging.INFO)

    if not logger.handlers:
        file_handler = logging.FileHandler(config.LOG_PATH)
