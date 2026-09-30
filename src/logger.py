"""
Application logging.
"""

import logging

from .config import LOG_DIR


LOG_FILE = LOG_DIR / "voice_assistant.log"


def get_logger():

    logger = logging.getLogger(
        "ndt_voice_assistant"
    )

    if logger.handlers:

        return logger

    logger.setLevel(logging.INFO)

    handler = logging.FileHandler(
        LOG_FILE,
        encoding="utf-8"
    )

    formatter = logging.Formatter(
        "%(asctime)s | "
        "%(levelname)s | "
        "%(message)s"
    )

    handler.setFormatter(formatter)

    logger.addHandler(handler)

    return logger