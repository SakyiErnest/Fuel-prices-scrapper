"""
Configuration module for the web scraping application.

This module loads environment variables using python-dotenv and provides
centralized configuration for the entire application. It includes settings
for scrape frequency, logging paths, request timeouts, and acceptable
price ranges.

To use: Import the Config object and access settings via attributes.
Example: from config import Config; timeout = Config.REQUEST_TIMEOUT
"""

import os
from pathlib import Path
from dotenv import load_dotenv

# Load environment variables from .env file
dotenv_path = Path(__file__).parent / '.env'
load_dotenv(dotenv_path=dotenv_path)


class Config:
    """
    Centralized configuration class with environment variable fallbacks.
    
    This class provides default values for all settings, which can be
    overridden by environment variables defined in the .env file.
    """
    
    # ========== Scraping Configuration ==========
    # How often to run scraping jobs (in seconds)
    SCRAPE_FREQUENCY = int(os.getenv('SCRAPE_FREQUENCY', 3600))
    
    # Request timeout in seconds
    REQUEST_TIMEOUT = int(os.getenv('REQUEST_TIMEOUT', 10))
    
    # User agent to use in HTTP requests
    USER_AGENT = os.getenv(
        'USER_AGENT',
        'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36'
    )
    
    # ========== Price Range Configuration ==========
    # Minimum acceptable price for items (in dollars)
    MIN_PRICE = float(os.getenv('MIN_PRICE', 0.0))
    
    # Maximum acceptable price for items (in dollars)
    MAX_PRICE = float(os.getenv('MAX_PRICE', 10000.0))
    
    # ========== Logging Configuration ==========
    # Directory to store log files
    LOG_DIR = Path(os.getenv('LOG_DIR', 'logs'))
    
    # Create logs directory if it doesn't exist
    LOG_DIR.mkdir(exist_ok=True)
    
    # Log file for general application logs
    LOG_FILE = LOG_DIR / os.getenv('LOG_FILE', 'app.log')
    
    # Log file for scraper-specific logs
    SCRAPER_LOG_FILE = LOG_DIR / os.getenv('SCRAPER_LOG_FILE', 'scraper.log')
    
    # Maximum size of each log file before rotation (in bytes)
    LOG_MAX_BYTES = int(os.getenv('LOG_MAX_BYTES', 10 * 1024 * 1024))  # 10 MB
    
    # Number of backup log files to keep
    LOG_BACKUP_COUNT = int(os.getenv('LOG_BACKUP_COUNT', 5))
    
    # Log level (DEBUG, INFO, WARNING, ERROR, CRITICAL)
    LOG_LEVEL = os.getenv('LOG_LEVEL', 'INFO')
    
    # ========== Database Configuration ==========
    # Path to the SQLite database file
    DATABASE_PATH = Path(os.getenv('DATABASE_PATH', 'app.db'))
    
    # ========== Web Server Configuration ==========
    # Host to bind the web server to
    WEB_HOST = os.getenv('WEB_HOST', '127.0.0.1')
    
    # Port to bind the web server to
    WEB_PORT = int(os.getenv('WEB_PORT', 5000))
    
    # Enable debug mode (should be False in production)
    DEBUG = os.getenv('DEBUG', 'False').lower() == 'true'
    
    # ========== Application Configuration ==========
    # Application environment (development, staging, production)
    ENVIRONMENT = os.getenv('ENVIRONMENT', 'development')
    
    @classmethod
    def to_dict(cls):
        """
        Return all configuration values as a dictionary.
        
        Useful for logging or debugging configuration at startup.
        """
        return {
            key: getattr(cls, key)
            for key in dir(cls)
            if not key.startswith('_') and key.isupper()
        }


if __name__ == '__main__':
    # Print all configuration values when run directly
    import json
    config_dict = Config.to_dict()
    # Convert Path objects to strings for JSON serialization
    config_dict = {
        k: str(v) if isinstance(v, Path) else v
        for k, v in config_dict.items()
    }
    print(json.dumps(config_dict, indent=2))
