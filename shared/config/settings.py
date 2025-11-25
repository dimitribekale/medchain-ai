"""Application settings and configuration."""

from functools import lru_cache
from typing import Any, Literal

from pydantic import Field, PostgresDsn, RedisDsn, validator
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    """Application settings loaded from environment variables."""

    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        case_sensitive=False,
        extra="ignore",
    )

    # Application
    app_name: str = Field(default="medchain-ai", description="Application name")
    app_version: str = Field(default="0.1.0", description="Application version")
    environment: Literal["development", "staging", "production"] = Field(
        default="development", description="Environment"
    )
    debug: bool = Field(default=False, description="Debug mode")
    log_level: Literal["DEBUG", "INFO", "WARNING", "ERROR", "CRITICAL"] = Field(
        default="INFO", description="Logging level"
    )

    # API Gateway
    api_gateway_host: str = Field(default="0.0.0.0", description="API Gateway host")
    api_gateway_port: int = Field(default=8000, description="API Gateway port")
    api_gateway_workers: int = Field(default=4, description="Number of workers")

    # Security
    secret_key: str = Field(..., description="Secret key for JWT")
    algorithm: str = Field(default="HS256", description="JWT algorithm")
    access_token_expire_minutes: int = Field(
        default=30, description="Access token expiration in minutes"
    )
    refresh_token_expire_days: int = Field(
        default=7, description="Refresh token expiration in days"
    )

    # Database
    database_url: PostgresDsn = Field(..., description="PostgreSQL connection URL")
    database_pool_size: int = Field(default=20, description="Database pool size")
    database_max_overflow: int = Field(default=10, description="Database max overflow")

    # Redis
    redis_url: RedisDsn = Field(..., description="Redis connection URL")
    redis_max_connections: int = Field(default=50, description="Redis max connections")

    # Celery
    celery_broker_url: RedisDsn = Field(..., description="Celery broker URL")
    celery_result_backend: RedisDsn = Field(..., description="Celery result backend URL")

    # Ollama
    ollama_base_url: str = Field(
        default="http://localhost:11434", description="Ollama API base URL"
    )
    ollama_model: str = Field(default="llama3.1:8b", description="Default Ollama model")
    ollama_timeout: int = Field(default=120, description="Ollama request timeout in seconds")
    ollama_cloud_api_key: str | None = Field(
        default=None, description="Ollama Cloud API key (optional)"
    )

    # HuggingFace
    huggingface_token: str | None = Field(
        default=None, description="HuggingFace API token (optional)"
    )
    huggingface_medical_model: str = Field(
        default="emilyalsentzer/Bio_ClinicalBERT",
        description="HuggingFace medical model",
    )

    # ChromaDB
    chroma_host: str = Field(default="localhost", description="ChromaDB host")
    chroma_port: int = Field(default=8001, description="ChromaDB port")
    chroma_collection_name: str = Field(
        default="medchain_embeddings", description="ChromaDB collection name"
    )

    # Solana
    solana_rpc_url: str = Field(
        default="http://localhost:8899", description="Solana RPC URL"
    )
    solana_network: Literal["localnet", "devnet", "testnet", "mainnet-beta"] = Field(
        default="devnet", description="Solana network"
    )
    solana_commitment: Literal["processed", "confirmed", "finalized"] = Field(
        default="confirmed", description="Solana commitment level"
    )
    solana_wallet_private_key: str | None = Field(
        default=None, description="Solana wallet private key (Base58)"
    )

    # IPFS
    ipfs_gateway: str = Field(
        default="https://ipfs.io/ipfs/", description="IPFS gateway URL"
    )
    ipfs_api_url: str = Field(
        default="http://localhost:5001", description="IPFS API URL"
    )
    pinata_api_key: str | None = Field(default=None, description="Pinata API key (optional)")
    pinata_secret_key: str | None = Field(
        default=None, description="Pinata secret key (optional)"
    )

    # Monitoring
    prometheus_port: int = Field(default=9090, description="Prometheus port")
    grafana_port: int = Field(default=3000, description="Grafana port")

    # Feature Flags
    enable_blockchain: bool = Field(default=True, description="Enable blockchain integration")
    enable_ipfs: bool = Field(default=True, description="Enable IPFS integration")
    enable_analytics: bool = Field(default=True, description="Enable analytics")

    # Rate Limiting
    rate_limit_per_minute: int = Field(default=60, description="Rate limit per minute")
    rate_limit_burst: int = Field(default=10, description="Rate limit burst")

    # CORS
    cors_origins: list[str] = Field(
        default=["http://localhost:3000", "http://localhost:8000"],
        description="CORS allowed origins",
    )
    cors_allow_credentials: bool = Field(
        default=True, description="CORS allow credentials"
    )

    # Service Ports
    agent_orchestrator_port: int = Field(default=8001, description="Agent orchestrator port")
    diagnosis_service_port: int = Field(default=8002, description="Diagnosis service port")
    records_service_port: int = Field(default=8003, description="Records service port")
    blockchain_service_port: int = Field(default=8004, description="Blockchain service port")
    consent_service_port: int = Field(default=8005, description="Consent service port")
    pharmacy_service_port: int = Field(default=8006, description="Pharmacy service port")
    analytics_service_port: int = Field(default=8007, description="Analytics service port")

    @validator("database_url", pre=True)
    def validate_database_url(cls, v: Any) -> str:
        """Validate and convert database URL."""
        if isinstance(v, str):
            return v
        return str(v)

    @validator("redis_url", "celery_broker_url", "celery_result_backend", pre=True)
    def validate_redis_url(cls, v: Any) -> str:
        """Validate and convert Redis URL."""
        if isinstance(v, str):
            return v
        return str(v)

    @property
    def is_production(self) -> bool:
        """Check if running in production."""
        return self.environment == "production"

    @property
    def is_development(self) -> bool:
        """Check if running in development."""
        return self.environment == "development"

    @property
    def chroma_url(self) -> str:
        """Get ChromaDB URL."""
        return f"http://{self.chroma_host}:{self.chroma_port}"


@lru_cache
def get_settings() -> Settings:
    """Get cached settings instance."""
    return Settings()
