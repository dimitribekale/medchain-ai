"""Logging configuration - The foundation of observability."""

import logging
import sys
from typing import Any
import json
from datetime import datetime


class StructuredFormatter(logging.Formatter):
    """
    Custom formatter that outputs logs as JSON.

    Why JSON?
    - Machine readable (easy to parse with tools like ELK, Datadog)
    - Structured fields (timestamp, level, message, context)
    - Better than string parsing
    """

    def format(self, record: logging.LogRecord) -> str:
        """Format log record as JSON."""
        log_data = {
            "timestamp": datetime.utcnow().isoformat(),
            "level": record.levelname,
            "logger": record.name,
            "message": record.getMessage(),
            "module": record.module,
            "function": record.funcName,
            "line": record.lineno,
        }

        # Add any extra fields passed to the logger
        # Example: logger.info("User logged in", extra={"user_id": "123"})
        if hasattr(record, "extra_fields"):
            log_data.update(record.extra_fields)

        # Add exception info if present
        if record.exc_info:
            log_data["exception"] = self.formatException(record.exc_info)

        return json.dumps(log_data)


class ContextLogger:
    """
    Logger wrapper that maintains context across async operations.

    Problem: In async systems, you need to track which request a log
belongs to.
    Solution: Bind context (like request_id) to the logger.

    Usage:
        logger = get_logger(__name__)
        logger = logger.bind(request_id="abc-123", user_id="user-456")
        logger.info("Processing request")  # Will include request_id and
user_id
    """

    def __init__(self, name: str, context: dict[str, Any] | None = None):
        self._logger = logging.getLogger(name)
        self._context = context or {}

    def bind(self, **kwargs: Any) -> "ContextLogger":
        """Create a new logger with additional context."""
        new_context = {**self._context, **kwargs}
        return ContextLogger(self._logger.name, new_context)

    def _log(self, level: int, message: str, **kwargs: Any) -> None:
        """Internal log method that adds context."""
        # Merge context with any additional fields
        extra_fields = {**self._context, **kwargs}
        self._logger.log(
            level,
            message,
            extra={"extra_fields": extra_fields}
        )

    def debug(self, message: str, **kwargs: Any) -> None:
        """Log debug message."""
        self._log(logging.DEBUG, message, **kwargs)

    def info(self, message: str, **kwargs: Any) -> None:
        """Log info message."""
        self._log(logging.INFO, message, **kwargs)

    def warning(self, message: str, **kwargs: Any) -> None:
        """Log warning message."""
        self._log(logging.WARNING, message, **kwargs)

    def error(self, message: str, **kwargs: Any) -> None:
        """Log error message."""
        self._log(logging.ERROR, message, **kwargs)

    def critical(self, message: str, **kwargs: Any) -> None:
        """Log critical message."""
        self._log(logging.CRITICAL, message, **kwargs)


def setup_logging(log_level: str = "INFO") -> None:
    """
    Configure logging for the entire application.

    Call this once at application startup.
    """
    # Get root logger
    root_logger = logging.getLogger()
    root_logger.setLevel(getattr(logging, log_level.upper()))

    # Remove existing handlers
    for handler in root_logger.handlers[:]:
        root_logger.removeHandler(handler)

    # Create console handler with our structured formatter
    console_handler = logging.StreamHandler(sys.stdout)
    console_handler.setFormatter(StructuredFormatter())
    root_logger.addHandler(console_handler)


def get_logger(name: str) -> ContextLogger:
    """
    Get a logger instance for a module.

    Convention: Always use __name__ as the logger name.
    Example: logger = get_logger(__name__)
    """
    return ContextLogger(name)