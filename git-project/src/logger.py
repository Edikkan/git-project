"""
Logging module for the application
"""
import logging
import sys

def setup_logger(name=__name__, level=logging.INFO):
    """Configure and return a logger instance"""
    logger = logging.getLogger(name)
    logger.setLevel(level)

    # Create console handler
    handler = logging.StreamHandler(sys.stdout)
    handler.setLevel(level)

    # Create formatter
    formatter = logging.Formatter(
        '%(asctime)s - %(name)s - %(levelname)s - %(message)s'
    )
    handler.setFormatter(formatter)

    # Add handler to logger
    logger.addHandler(handler)

    return logger

# Global logger instance
app_logger = setup_logger("devops-app")
