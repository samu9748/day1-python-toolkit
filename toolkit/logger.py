import logging
import json
from .config import LOG_LEVEL


class JsonFormatter(logging.Formatter):
    def format(self, record):
        return json.dumps({
            "time": self.formatTime(record),
            "level": record.levelname,
            "module": record.module,
            "message": record.getMessage(),
        })


def get_logger(name="toolkit"):
    logger = logging.getLogger(name)
    if not logger.handlers:
        h = logging.StreamHandler()
        h.setFormatter(JsonFormatter())
        logger.addHandler(h)

        fh = logging.FileHandler("app.log")
        fh.setFormatter(JsonFormatter())
        logger.addHandler(fh)

        logger.setLevel(LOG_LEVEL)
    return logger