"""
Logging module for the application
"""
import logging
import sys

def setup_logger(name=__name__, level=logging.INFO):
    """Configure and return a logger instance"""
    # Ensure we get a fresh logger
    logger = logging.getLogger(name)

    # Remove existing handlers to avoid duplicates
    logger.handlers.clear()

    logger.setLevel(level)

    # Create console handler
    handler = logging.StreamHandler(sys.stdout)
    handler.setLevel(level)

    # Create formatter
    formatter = logging.Formatter(
        '%(asctime)s - %(name)s - %(levelname)s - %(message)s',
        datefmt='%Y-%m-%d %H:%M:%S'
    )
    handler.setFormatter(formatter)

    # Add handler to logger
    logger.addHandler(handler)

    # Prevent propagation to root logger
    logger.propagate = False

    return logger

# Global logger instance - will be configured by app
app_logger = logging.getLogger("devops-app")
