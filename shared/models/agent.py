"""Agent-related Pydantic models."""

from enum import Enum
from typing import Any
from uuid import UUID

from pydantic import Field

from shared.models.base import BaseModel, TimestampMixin, UUIDMixin


class AgentType(str, Enum):
    """Types of AI agents in the system."""

    COORDINATOR = "coordinator"
    DIAGNOSIS = "diagnosis"
    RECORDS = "records"
    CONSENT = "consent"
    PHARMACY = "pharmacy"
    SCHEDULING = "scheduling"
    INSURANCE = "insurance"
    ANALYTICS = "analytics"
    ALERTS = "alerts"


class AgentStatus(str, Enum):
    """Status of agent execution."""

    IDLE = "idle"
    PROCESSING = "processing"
    COMPLETED = "completed"
    FAILED = "failed"
    CANCELLED = "cancelled"


class AgentMessage(BaseModel):
    """Message passed between agents."""

    role: str = Field(description="Message role (user, assistant, system)")
    content: str = Field(description="Message content")
    metadata: dict[str, Any] = Field(default_factory=dict, description="Additional metadata")


class AgentTask(UUIDMixin, TimestampMixin):
    """Task assigned to an agent."""

    agent_type: AgentType = Field(description="Type of agent to execute task")
    patient_id: UUID | None = Field(default=None, description="Associated patient ID")
    input_data: dict[str, Any] = Field(description="Input data for the task")
    priority: int = Field(default=5, ge=1, le=10, description="Task priority (1=highest, 10=lowest)")
    status: AgentStatus = Field(default=AgentStatus.IDLE, description="Current task status")
    result: dict[str, Any] | None = Field(default=None, description="Task execution result")
    error: str | None = Field(default=None, description="Error message if failed")
    execution_time_ms: int | None = Field(
        default=None, description="Execution time in milliseconds"
    )
    parent_task_id: UUID | None = Field(
        default=None, description="Parent task ID for sub-tasks"
    )


class AgentResponse(BaseModel):
    """Response from an agent."""

    success: bool = Field(description="Whether the task succeeded")
    result: dict[str, Any] | None = Field(default=None, description="Task result data")
    message: str = Field(description="Human-readable message")
    confidence: float = Field(
        default=1.0, ge=0.0, le=1.0, description="Confidence score (0-1)"
    )
    metadata: dict[str, Any] = Field(default_factory=dict, description="Additional metadata")


class AgentMetrics(TimestampMixin):
    """Metrics for agent performance tracking."""

    agent_type: AgentType = Field(description="Type of agent")
    total_tasks: int = Field(default=0, description="Total tasks processed")
    successful_tasks: int = Field(default=0, description="Successfully completed tasks")
    failed_tasks: int = Field(default=0, description="Failed tasks")
    average_execution_time_ms: float = Field(
        default=0.0, description="Average execution time"
    )
    average_confidence: float = Field(default=0.0, description="Average confidence score")

    @property
    def success_rate(self) -> float:
        """Calculate success rate."""
        if self.total_tasks == 0:
            return 0.0
        return self.successful_tasks / self.total_tasks
