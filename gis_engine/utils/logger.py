"""Logging utilities for GIS operations."""

import logging


class Logger:
    """Configure and manage logging for GIS operations."""
    
    def __init__(self, name='gis_engine'):
        """Initialize logger.
        
        Args:
            name: Logger name.
        """
        self.logger = logging.getLogger(name)
    
    def setup(self, level=logging.INFO, log_file=None):
        """Setup logger configuration.
        
        Args:
            level: Logging level.
            log_file: Optional file to write logs to.
        """
        handler = logging.StreamHandler()
        formatter = logging.Formatter('%(asctime)s - %(name)s - %(levelname)s - %(message)s')
        handler.setFormatter(formatter)
        self.logger.addHandler(handler)
        self.logger.setLevel(level)
    
    def info(self, message):
        """Log info message."""
        self.logger.info(message)
    
    def warning(self, message):
        """Log warning message."""
        self.logger.warning(message)
    
    def error(self, message):
        """Log error message."""
        self.logger.error(message)
