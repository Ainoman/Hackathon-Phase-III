import logging
import os
from datetime import datetime
from typing import Optional

def setup_logger(name: str = __name__, level: Optional[str] = None) -> logging.Logger:
    """
    Set up a logger with standardized configuration.

    Args:
        name: Logger name (defaults to __name__)
        level: Logging level (defaults to LOG_LEVEL env var or INFO)

    Returns:
        Configured logger instance
    """
    if level is None:
        level = os.getenv("LOG_LEVEL", "INFO")

    logger = logging.getLogger(name)

    # Avoid adding multiple handlers if logger already exists
    if logger.handlers:
        return logger

    # Set the logging level
    logger.setLevel(getattr(logging, level.upper()))

    # Create a formatter
    formatter = logging.Formatter(
        '%(asctime)s - %(name)s - %(levelname)s - %(message)s'
    )

    # Create console handler
    console_handler = logging.StreamHandler()
    console_handler.setFormatter(formatter)
    logger.addHandler(console_handler)

    return logger


def log_api_call(endpoint: str, method: str, user_id: str = None, status_code: int = None):
    """
    Log an API call with structured information.

    Args:
        endpoint: API endpoint that was called
        method: HTTP method used
        user_id: ID of the user making the request (if authenticated)
        status_code: HTTP status code returned
    """
    logger = setup_logger("api")
    user_info = f"User: {user_id}" if user_id else "User: anonymous"
    status_info = f"Status: {status_code}" if status_code else ""

    logger.info(f"API CALL - {method} {endpoint} - {user_info} {status_code}")


def log_error(error: Exception, context: str = ""):
    """
    Log an error with context information.

    Args:
        error: Exception that occurred
        context: Additional context about where the error occurred
    """
    logger = setup_logger("error")
    logger.error(f"ERROR in {context}: {str(error)}", exc_info=True)


# Create a default logger instance
default_logger = setup_logger()

if __name__ == "__main__":
    # Example usage
    logger = setup_logger()
    logger.info("Logger initialized successfully")