from __future__ import annotations
import logging
from pythonjsonlogger import jsonlogger

def setup_logging(level: str = "INFO", json_mode: bool = True) -> None:
    logger = logging.getLogger()
    logger.setLevel(level.upper())
    handler = logging.StreamHandler()
    if json_mode:
        formatter = jsonlogger.JsonFormatter("%(levelname)s %(name)s %(message)s")
    else:
        formatter = logging.Formatter("[%(levelname)s] %(name)s: %(message)s")
    handler.setFormatter(formatter)
    logger.handlers.clear()
    logger.addHandler(handler)
