import logging
import os

def setup_logger(name="trading_bot"):
    logger = logging.getLogger(name)
    logger.setLevel(logging.DEBUG)

    # dont add handlers twice
    if logger.handlers:
        return logger

    os.makedirs("logs", exist_ok=True)

    # file handler - logs everything
    fh = logging.FileHandler("logs/bot.log")
    fh.setLevel(logging.DEBUG)

    # console handler - only important stuff
    ch = logging.StreamHandler()
    ch.setLevel(logging.INFO)

    fmt = logging.Formatter("%(asctime)s [%(levelname)s] %(message)s", datefmt="%Y-%m-%d %H:%M:%S")
    fh.setFormatter(fmt)
    ch.setFormatter(fmt)

    logger.addHandler(fh)
    logger.addHandler(ch)

    return logger
