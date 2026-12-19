import logging
from pathlib import Path
from logging.handlers import RotatingFileHandler


log_directory = Path("logs")
log_directory.mkdir(parents=True, exist_ok=True)

handler = RotatingFileHandler(
    log_directory / "application.log",
    maxBytes=1024*1024,
    backupCount=3,
    encoding="utf-8",
)

formatter = logging.Formatter(
    "%(asctime)s | %(levelname)s | %(message)s",
    datefmt="%Y-%m-%d %H:%M:%S%z",
)
handler.setFormatter(formatter)

logger = logging.getLogger("MyLogger")
logger.setLevel(logging.DEBUG)
logger.propagate = False
logger.addHandler(handler)

logger.info("Logging system initialized")

logger.debug("Debugging application")
logger.info("application started successsfully")
logger.warning("low memory warning")
logger.error("An error occured")
print("Logging system executed successfully!")