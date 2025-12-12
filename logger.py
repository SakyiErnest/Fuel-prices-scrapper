"""
Logging configuration module for the web scraping application.

This module sets up a centralized logging system that writes to both
console and rotating log files. It ensures consistent logging across
all modules in the application.

To use: from logger import setup_logging, get_logger
    setup_logging()  # Call once at application startup
    logger = get_logger(__name__)  # Get logger in each module
"""

import logging
import sys
from logging.handlers import RotatingFileHandler

from config import Config


def setup_logging():
    """
    Initialize the logging system for the application.
    
    Sets up both console and file handlers with appropriate formatters
    and log levels. This should be called once at application startup.
    """
    
    # Define log format with timestamp, level, logger name, and message
    log_format = logging.Formatter(
        '%(asctime)s - %(name)s - %(levelname)s - %(message)s',
        datefmt='%Y-%m-%d %H:%M:%S'
    )
    
    # Get the root logger
    root_logger = logging.getLogger()
    root_logger.setLevel(Config.LOG_LEVEL)
    
    # Remove any existing handlers to avoid duplicates
    root_logger.handlers.clear()
    
    # ========== Console Handler ==========
    # Log to console (stdout) for immediate visibility
    console_handler = logging.StreamHandler(sys.stdout)
    console_handler.setLevel(Config.LOG_LEVEL)
    console_handler.setFormatter(log_format)
    root_logger.addHandler(console_handler)
    
    # ========== File Handler with Rotation ==========
    # Log to file with automatic rotation when size limit is reached
    file_handler = RotatingFileHandler(
        filename=Config.LOG_FILE,
        maxBytes=Config.LOG_MAX_BYTES,
        backupCount=Config.LOG_BACKUP_COUNT
    )
    file_handler.setLevel(Config.LOG_LEVEL)
    file_handler.setFormatter(log_format)
    root_logger.addHandler(file_handler)
    
    # ========== Scraper-specific File Handler ==========
    # Dedicated log file for scraper-related messages
    scraper_logger = logging.getLogger('scraper')
    scraper_logger.setLevel(Config.LOG_LEVEL)
    
    scraper_handler = RotatingFileHandler(
        filename=Config.SCRAPER_LOG_FILE,
        maxBytes=Config.LOG_MAX_BYTES,
        backupCount=Config.LOG_BACKUP_COUNT
    )
    scraper_handler.setLevel(Config.LOG_LEVEL)
    scraper_handler.setFormatter(log_format)
    scraper_logger.addHandler(scraper_handler)


def get_logger(name):
    """
    Get a logger instance for a specific module.
    
    Args:
        name: The name of the logger (usually __name__ of the calling module)
    
    Returns:
        A configured logger instance.
    
    Example:
        logger = get_logger(__name__)
        logger.info('Application started')
    """
    return logging.getLogger(name)
