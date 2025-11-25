"""Custom exceptions for MedChain AI."""

from shared.exceptions.base import (
    MedChainException,
    AgentException,
    BlockchainException,
    DatabaseException,
    ValidationException,
    AuthenticationException,
    AuthorizationException,
    NotFoundException,
    ConflictException,
    RateLimitException,
)

__all__ = [
    "MedChainException",
    "AgentException",
    "BlockchainException",
    "DatabaseException",
    "ValidationException",
    "AuthenticationException",
    "AuthorizationException",
    "NotFoundException",
    "ConflictException",
    "RateLimitException",
]
