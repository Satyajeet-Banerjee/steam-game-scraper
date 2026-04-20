# utils/logger.py

import logging
import os


def setup_logger(name="game_pipeline", log_file="logs/app.log"):
    os.makedirs("logs", exist_ok=True)

    logger = logging.getLogger(name)
    logger.setLevel(logging.DEBUG)

    # Avoid duplicate handlers
    if logger.handlers:
        return logger

    # -------------------------------
    # File Handler (Detailed logs)
    # -------------------------------
    file_handler = logging.FileHandler(log_file)
    file_handler.setLevel(logging.DEBUG)

    # -------------------------------
    # Console Handler (Clean logs)
    # -------------------------------
    console_handler = logging.StreamHandler()
    console_handler.setLevel(logging.INFO)

    # -------------------------------
    # Formatter
    # -------------------------------
    formatter = logging.Formatter(
        "%(asctime)s | %(levelname)s | %(name)s | %(message)s"
    )

    file_handler.setFormatter(formatter)
    console_handler.setFormatter(formatter)

    # -------------------------------
    # Add Handlers
    # -------------------------------
    logger.addHandler(file_handler)
    logger.addHandler(console_handler)

    return logger