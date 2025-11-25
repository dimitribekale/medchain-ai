"""Base exception classes for MedChain AI."""

from typing import Any


class MedChainException(Exception):
    """Base exception for all MedChain errors."""

    def __init__(
        self,
        message: str,
        code: str | None = None,
        details: dict[str, Any] | None = None,
    ) -> None:
        """Initialize exception.

        Args:
            message: Error message
            code: Error code for client identification
            details: Additional error details
        """
        super().__init__(message)
        self.message = message
        self.code = code or self.__class__.__name__
        self.details = details or {}


class AgentException(MedChainException):
    """Exception raised by AI agents."""

    pass


class BlockchainException(MedChainException):
    """Exception raised during blockchain operations."""

    pass


class DatabaseException(MedChainException):
    """Exception raised during database operations."""

    pass


class ValidationException(MedChainException):
    """Exception raised during data validation."""

    pass


class AuthenticationException(MedChainException):
    """Exception raised during authentication."""

    pass


class AuthorizationException(MedChainException):
    """Exception raised during authorization checks."""

    pass


class NotFoundException(MedChainException):
    """Exception raised when resource is not found."""

    pass


class ConflictException(MedChainException):
    """Exception raised when resource conflict occurs."""

    pass


class RateLimitException(MedChainException):
    """Exception raised when rate limit is exceeded."""

    pass
