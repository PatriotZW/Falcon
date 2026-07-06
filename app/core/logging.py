import logging
import sys
from app.core.config import settings

def setup_logging():
    log_level = "DEBUG" if settings.debug else "INFO"

    logging.basicConfig(
        level=log_level,
        format="%(asctime)s | %(levelname)s | %(name)s | %(message)s",
        handlers=[logging.StreamHandler(sys.stdout)],
    )

    logger = logging.getLogger("falcon")

    logger.info("Logging system initialized")
    logger.info(f"Environment: {'development' if settings.debug else 'production'}")

    return logger

logger = logging.getLogger("falcon")