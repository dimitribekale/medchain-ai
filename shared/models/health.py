"""Health check models for service monitoring."""

from enum import Enum

from pydantic import Field

from shared.models.base import BaseModel


class ServiceStatus(str, Enum):
    """Service health status."""

    HEALTHY = "healthy"
    DEGRADED = "degraded"
    UNHEALTHY = "unhealthy"


class ComponentHealth(BaseModel):
    """Health status of a service component."""

    name: str = Field(description="Component name")
    status: ServiceStatus = Field(description="Component status")
    message: str | None = Field(default=None, description="Status message")
    response_time_ms: float | None = Field(default=None, description="Response time in ms")


class HealthCheck(BaseModel):
    """Overall health check response."""

    service: str = Field(description="Service name")
    status: ServiceStatus = Field(description="Overall status")
    version: str = Field(description="Service version")
    components: list[ComponentHealth] = Field(
        default_factory=list, description="Component health checks"
    )

    @property
    def is_healthy(self) -> bool:
        """Check if service is healthy."""
        return self.status == ServiceStatus.HEALTHY
