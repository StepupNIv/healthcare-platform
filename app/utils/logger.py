import logging
import os
from logging.handlers import RotatingFileHandler


def setup_logger(log_level="INFO", log_file="/tmp/healthcare-app.log"):
    level = getattr(logging, log_level.upper(), logging.INFO)
    fmt = "%(asctime)s | %(levelname)-8s | %(name)s | %(message)s"
    datefmt = "%Y-%m-%d %H:%M:%S"

    root = logging.getLogger()
    root.setLevel(level)

    if not root.handlers:
        stream_handler = logging.StreamHandler()
        stream_handler.setLevel(level)
        stream_handler.setFormatter(logging.Formatter(fmt, datefmt=datefmt))
        root.addHandler(stream_handler)

    os.makedirs(os.path.dirname(log_file), exist_ok=True)
    file_handler = RotatingFileHandler(log_file, maxBytes=10 * 1024 * 1024, backupCount=5)
    file_handler.setLevel(level)
    file_handler.setFormatter(logging.Formatter(fmt, datefmt=datefmt))

    if not any(isinstance(h, RotatingFileHandler) and getattr(h, 'baseFilename', '') == file_handler.baseFilename for h in root.handlers):
        root.addHandler(file_handler)

    logging.getLogger("werkzeug").setLevel(logging.WARNING)
