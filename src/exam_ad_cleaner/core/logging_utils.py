import logging
from rich.logging import RichHandler

def setup_logger(name: str = "exam_ad_cleaner") -> logging.Logger:
    """
    Sets up a Rich logger.
    """
    logger = logging.getLogger(name)
    if not logger.handlers:
        logger.setLevel(logging.INFO)
        handler = RichHandler(rich_tracebacks=True, show_time=False)
        formatter = logging.Formatter("%(message)s")
        handler.setFormatter(formatter)
        logger.addHandler(handler)
    return logger
