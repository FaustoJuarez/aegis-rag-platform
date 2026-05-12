from __future__ import annotations

import pytest
from aegis.core import (
    ApiGatewaySettings,
    EvaluationServiceSettings,
    IngestionWorkerSettings,
    RetrievalServiceSettings,
)


def test_api_gateway_settings_read_environment(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setenv("AEGIS_ENV", "test")
    monkeypatch.setenv("AEGIS_API_GATEWAY_HOST", "127.0.0.1")
    monkeypatch.setenv("AEGIS_API_GATEWAY_PORT", "9000")

    settings = ApiGatewaySettings()

    assert settings.environment == "test"
    assert settings.host == "127.0.0.1"
    assert settings.port == 9000


def test_retrieval_service_settings_have_expected_service_name() -> None:
    settings = RetrievalServiceSettings()

    assert settings.service_name == "retrieval-service"


def test_evaluation_service_settings_default_metrics_path() -> None:
    settings = EvaluationServiceSettings()

    assert settings.metrics_path == "/metrics"


def test_ingestion_worker_settings_default_broker() -> None:
    settings = IngestionWorkerSettings()

    assert settings.celery_broker_url.endswith("/1")
