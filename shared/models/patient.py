"""Patient-related Pydantic models."""

from datetime import date, datetime
from enum import Enum
from typing import Any
from uuid import UUID

from pydantic import Field, EmailStr

from shared.models.base import BaseModel, TimestampMixin, UUIDMixin


class Gender(str, Enum):
    """Patient gender."""

    MALE = "male"
    FEMALE = "female"
    OTHER = "other"
    UNKNOWN = "unknown"


class BloodType(str, Enum):
    """Blood type."""

    A_POSITIVE = "A+"
    A_NEGATIVE = "A-"
    B_POSITIVE = "B+"
    B_NEGATIVE = "B-"
    AB_POSITIVE = "AB+"
    AB_NEGATIVE = "AB-"
    O_POSITIVE = "O+"
    O_NEGATIVE = "O-"
    UNKNOWN = "unknown"


class Patient(UUIDMixin, TimestampMixin):
    """Patient information."""

    wallet_address: str = Field(description="Solana wallet address")
    first_name: str = Field(description="Patient first name")
    last_name: str = Field(description="Patient last name")
    date_of_birth: date = Field(description="Date of birth")
    gender: Gender = Field(description="Patient gender")
    email: EmailStr = Field(description="Email address")
    phone: str | None = Field(default=None, description="Phone number")
    blood_type: BloodType = Field(default=BloodType.UNKNOWN, description="Blood type")
    allergies: list[str] = Field(default_factory=list, description="Known allergies")
    chronic_conditions: list[str] = Field(
        default_factory=list, description="Chronic conditions"
    )
    emergency_contact_name: str | None = Field(default=None, description="Emergency contact name")
    emergency_contact_phone: str | None = Field(
        default=None, description="Emergency contact phone"
    )

    @property
    def full_name(self) -> str:
        """Get full name."""
        return f"{self.first_name} {self.last_name}"

    @property
    def age(self) -> int:
        """Calculate age from date of birth."""
        today = date.today()
        return (
            today.year
            - self.date_of_birth.year
            - ((today.month, today.day) < (self.date_of_birth.month, self.date_of_birth.day))
        )


class RecordType(str, Enum):
    """Medical record type."""

    DIAGNOSIS = "diagnosis"
    LAB_RESULT = "lab_result"
    PRESCRIPTION = "prescription"
    IMAGING = "imaging"
    CLINICAL_NOTE = "clinical_note"
    VACCINATION = "vaccination"
    PROCEDURE = "procedure"


class MedicalRecord(UUIDMixin, TimestampMixin):
    """Medical record."""

    patient_id: UUID = Field(description="Associated patient ID")
    record_type: RecordType = Field(description="Type of medical record")
    title: str = Field(description="Record title")
    description: str | None = Field(default=None, description="Record description")
    data: dict[str, Any] = Field(description="Structured record data")
    ipfs_hash: str | None = Field(default=None, description="IPFS hash for files")
    provider_id: UUID | None = Field(default=None, description="Healthcare provider ID")
    facility: str | None = Field(default=None, description="Healthcare facility")
    record_date: datetime = Field(description="Date of the record")
    is_encrypted: bool = Field(default=True, description="Whether data is encrypted")


class ConsentCategory(str, Enum):
    """Data categories for consent."""

    DIAGNOSIS = "diagnosis"
    LAB_RESULTS = "lab_results"
    IMAGING = "imaging"
    PRESCRIPTIONS = "prescriptions"
    CLINICAL_NOTES = "clinical_notes"
    ALL = "all"


class Consent(UUIDMixin, TimestampMixin):
    """Patient consent for data access."""

    patient_id: UUID = Field(description="Patient ID")
    nft_address: str | None = Field(default=None, description="Consent NFT address on Solana")
    data_categories: list[ConsentCategory] = Field(
        description="Categories of data consented"
    )
    authorized_entities: list[str] = Field(
        description="Authorized entities (wallet addresses or IDs)"
    )
    purpose: str = Field(description="Purpose of data access")
    expiry_date: datetime | None = Field(default=None, description="Consent expiry date")
    is_revoked: bool = Field(default=False, description="Whether consent is revoked")
    revoked_at: datetime | None = Field(default=None, description="Revocation timestamp")
    blockchain_tx_hash: str | None = Field(
        default=None, description="Blockchain transaction hash"
    )

    @property
    def is_active(self) -> bool:
        """Check if consent is active."""
        if self.is_revoked:
            return False
        if self.expiry_date and self.expiry_date < datetime.utcnow():
            return False
        return True
