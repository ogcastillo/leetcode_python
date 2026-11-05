"""Shared logging setup so each module can get a configured logger in one line."""

import logging

DEFAULT_FORMAT = "%(asctime)s %(levelname)-8s %(name)s: %(funcName)s: %(message)s"
DEFAULT_DATEFMT = "%Y-%m-%d %H:%M:%S"


def get_logger(name: str, level: int = logging.INFO) -> logging.Logger:
    """Return a logger for `name` with a stream handler attached once.

    Safe to call from many modules: the handler is only added if the logger
    has none yet, so messages are not printed twice.
    """
    logger = logging.getLogger(name)
    logger.setLevel(level)

    if not logger.handlers:
        handler = logging.StreamHandler()
        handler.setFormatter(logging.Formatter(DEFAULT_FORMAT, DEFAULT_DATEFMT))
        logger.addHandler(handler)
        logger.propagate = False

    return logger
