import logging
import config

def setup_logger():
    logger = logging.getLogger("FIM_SYSTEM")
    logger.setLevel(logging.INFO)

    if not logger.handlers:
        file_handler = logging.FileHandler(config.LOG_PATH)

        log_format = "[%(asctime)s] [%(levelname)s] %(message)s"
        time_format = "%Y-%m-%d %H:%M:%S"
        formatter = logging.Formatter(log_format, datefmt=time_format)
        
        file_handler.setFormatter(formatter)
        logger.addHandler(file_handler)

    return logger

# Global logger object to import across files
audit_logger = setup_logger()