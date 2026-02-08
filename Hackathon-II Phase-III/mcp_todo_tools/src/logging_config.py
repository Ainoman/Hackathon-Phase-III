import logging
import sys
import json
from datetime import datetime
from enum import Enum
from typing import Dict, Any
import os

class LogLevel(Enum):
    DEBUG = "DEBUG"
    INFO = "INFO"
    WARNING = "WARNING"
    ERROR = "ERROR"
    CRITICAL = "CRITICAL"

class StructuredFormatter(logging.Formatter):
    """Custom formatter that outputs structured JSON logs"""

    def format(self, record):
        log_entry = {
            "timestamp": datetime.fromtimestamp(record.created).isoformat(),
            "level": record.levelname,
            "logger": record.name,
            "message": record.getMessage(),
            "module": record.module,
            "function": record.funcName,
            "line": record.lineno
        }

        # Add exception info if present
        if record.exc_info:
            log_entry["exception"] = self.formatException(record.exc_info)

        # Add any extra fields
        for key, value in record.__dict__.items():
            if key not in (
                'name', 'msg', 'args', 'levelname', 'levelno', 'pathname',
                'filename', 'module', 'lineno', 'funcName', 'created',
                'msecs', 'relativeCreated', 'thread', 'threadName',
                'processName', 'process', 'getMessage', 'exc_info',
                'exc_text', 'stack_info'
            ):
                log_entry[key] = value

        return json.dumps(log_entry)

def setup_logging(level: str = None) -> None:
    """
    Set up structured logging for the application
    """
    # Get log level from environment, default to INFO
    log_level_str = level or os.getenv("LOG_LEVEL", "INFO").upper()
    log_level = getattr(logging, log_level_str, logging.INFO)

    # Create root logger
    root_logger = logging.getLogger()
    root_logger.setLevel(log_level)

    # Clear any existing handlers
    root_logger.handlers.clear()

    # Create console handler with structured formatter
    console_handler = logging.StreamHandler(sys.stdout)
    console_handler.setFormatter(StructuredFormatter())

    # Add handler to root logger
    root_logger.addHandler(console_handler)

def get_logger(name: str) -> logging.Logger:
    """
    Get a named logger instance
    """
    return logging.getLogger(name)

# Pre-configured loggers for common use cases
app_logger = get_logger("task_agent.app")
nlp_logger = get_logger("task_agent.nlp")
orchestration_logger = get_logger("task_agent.orchestration")
security_logger = get_logger("task_agent.security")
api_logger = get_logger("task_agent.api")

def log_api_call(user_id: str, endpoint: str, method: str, duration_ms: float, success: bool):
    """
    Log an API call with structured data
    """
    api_logger.info(
        "API call completed",
        extra={
            "user_id": user_id,
            "endpoint": endpoint,
            "method": method,
            "duration_ms": duration_ms,
            "success": success
        }
    )

def log_nlp_processing(user_input: str, detected_intent: str, extracted_params: Dict[str, Any]):
    """
    Log NLP processing with structured data
    """
    nlp_logger.debug(
        "NLP processing completed",
        extra={
            "user_input": user_input,
            "detected_intent": detected_intent,
            "extracted_params": extracted_params
        }
    )

def log_security_event(event_type: str, user_id: str = None, ip_address: str = None, details: str = None):
    """
    Log a security event
    """
    security_logger.warning(
        "Security event detected",
        extra={
            "event_type": event_type,
            "user_id": user_id,
            "ip_address": ip_address,
            "details": details
        }
    )