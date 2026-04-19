import traceback
from datetime import datetime
import os
import sys
from logging.handlers import RotatingFileHandler
import logging

class ErrorLogger:
    def __init__(self, log_file="error_log.txt", max_bytes=1024*1024, backup_count=5):
        """
        Initialize error logger with rotation
        max_bytes: Maximum size of each log file (default 1MB)
        backup_count: Number of backup files to keep (default 5)
        """
        self.log_file = log_file
        
        try:
            # Ensure the directory exists
            log_dir = os.path.dirname(self.log_file)
            if log_dir and not os.path.exists(log_dir):
                os.makedirs(log_dir)
            
            # Set up rotating file handler
            self.logger = logging.getLogger('GameErrorLogger')
            self.logger.setLevel(logging.ERROR)
            
            # Create rotating file handler
            file_handler = RotatingFileHandler(
                self.log_file,
                maxBytes=max_bytes,
                backupCount=backup_count
            )
            file_handler.setLevel(logging.ERROR)
            
            # Create console handler with a higher log level
            console_handler = logging.StreamHandler(sys.stderr)
            console_handler.setLevel(logging.ERROR)
            
            # Create formatter and add it to the handlers
            formatter = logging.Formatter(
                '\n%(asctime)s - %(name)s - %(levelname)s\n'
                'Message: %(message)s\n'
                '='*50
            )
            file_handler.setFormatter(formatter)
            console_handler.setFormatter(formatter)
            
            # Add the handlers to the logger
            self.logger.addHandler(file_handler)
            self.logger.addHandler(console_handler)
            
            # Log initialization
            self.logger.info(f"Logger initialized at {datetime.now()}")
            
        except Exception as e:
            print(f"Error initializing logger: {str(e)}", file=sys.stderr)
            # Fallback to basic file if rotation setup fails
            self.log_file = "local_error_log.txt"
    
    def log_error(self, error):
        """Log an error with full traceback information"""
        try:
            error_type = type(error).__name__
            error_traceback = traceback.format_exc()
            
            error_message = (
                f"Error Type: {error_type}\n"
                f"Error Message: {str(error)}\n"
                f"Traceback:\n{error_traceback}"
            )
            
            # Log to file and stderr
            self.logger.error(error_message)
                
        except Exception as e:
            # If logging fails, at least print to stderr
            print(f"Error logging failed: {str(e)}", file=sys.stderr)
            print(f"Original error: {str(error)}", file=sys.stderr)
            print(f"Traceback: {traceback.format_exc()}", file=sys.stderr) 