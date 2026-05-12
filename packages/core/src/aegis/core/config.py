from __future__ import annotations

from typing import ClassVar

from pydantic import Field
from pydantic_settings import BaseSettings, SettingsConfigDict


class BaseServiceSettings(BaseSettings):
    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        extra="ignore",
        frozen=True,
    )

    service_name: ClassVar[str] = "aegis-service"

    environment: str = Field(default="development", validation_alias="AEGIS_ENV")
    log_level: str = Field(default="INFO", validation_alias="AEGIS_LOG_LEVEL")
    enable_metrics: bool = Field(default=True, validation_alias="AEGIS_ENABLE_METRICS")
    enable_tracing: bool = Field(default=False, validation_alias="AEGIS_ENABLE_TRACING")
    metrics_path: str = Field(default="/metrics", validation_alias="AEGIS_METRICS_PATH")
    otel_exporter_otlp_endpoint: str = Field(
        default="http://localhost:4317",
        validation_alias="AEGIS_OTEL_EXPORTER_OTLP_ENDPOINT",
    )
    database_url: str = Field(
        default="postgresql+psycopg://aegis:aegis@localhost:5432/aegis",
        validation_alias="AEGIS_DATABASE_URL",
    )
    redis_url: str = Field(
        default="redis://localhost:6379/0",
        validation_alias="AEGIS_REDIS_URL",
    )
    celery_broker_url: str = Field(
        default="redis://localhost:6379/1",
        validation_alias="AEGIS_CELERY_BROKER_URL",
    )
    celery_result_backend: str = Field(
        default="redis://localhost:6379/2",
        validation_alias="AEGIS_CELERY_RESULT_BACKEND",
    )

    @property
    def resource_attributes(self) -> dict[str, str]:
        return {
            "service.name": self.service_name,
            "deployment.environment": self.environment,
        }


class ApiGatewaySettings(BaseServiceSettings):
    service_name: ClassVar[str] = "api-gateway"
    host: str = Field(default="0.0.0.0", validation_alias="AEGIS_API_GATEWAY_HOST")
    port: int = Field(default=8000, validation_alias="AEGIS_API_GATEWAY_PORT")


class RetrievalServiceSettings(BaseServiceSettings):
    service_name: ClassVar[str] = "retrieval-service"
    host: str = Field(default="0.0.0.0", validation_alias="AEGIS_RETRIEVAL_SERVICE_HOST")
    port: int = Field(default=8001, validation_alias="AEGIS_RETRIEVAL_SERVICE_PORT")


class EvaluationServiceSettings(BaseServiceSettings):
    service_name: ClassVar[str] = "evaluation-service"
    host: str = Field(default="0.0.0.0", validation_alias="AEGIS_EVALUATION_SERVICE_HOST")
    port: int = Field(default=8002, validation_alias="AEGIS_EVALUATION_SERVICE_PORT")


class IngestionWorkerSettings(BaseServiceSettings):
    service_name: ClassVar[str] = "ingestion-worker"
