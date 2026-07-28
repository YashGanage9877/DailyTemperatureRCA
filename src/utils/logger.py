import logging
from pathlib import Path

from config.config import LOG_DIR

LOG_FILE = LOG_DIR / "daily_rca.log"

logger = logging.getLogger("Daily_RCA")

logger.setLevel(logging.INFO)

logger.handlers.clear()

formatter = logging.Formatter(
    "%(asctime)s | %(levelname)s | %(message)s",
    datefmt="%d-%m-%Y %H:%M:%S",
)

# File Handler
file_handler = logging.FileHandler(LOG_FILE)

file_handler.setFormatter(formatter)

# Console Handler
console_handler = logging.StreamHandler()

console_handler.setFormatter(formatter)

logger.addHandler(file_handler)

logger.addHandler(console_handler)