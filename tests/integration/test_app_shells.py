from __future__ import annotations

import pytest
from aegis.app.api_gateway.factory import create_app as create_api_gateway
from aegis.app.evaluation_service.factory import create_app as create_evaluation_service
from aegis.app.retrieval_service.factory import create_app as create_retrieval_service
from aegis.core import ApiGatewaySettings, EvaluationServiceSettings, RetrievalServiceSettings
from httpx import ASGITransport, AsyncClient


@pytest.mark.anyio
async def test_api_gateway_health_and_metrics() -> None:
    app = create_api_gateway(ApiGatewaySettings(enable_tracing=False))

    async with app.router.lifespan_context(app), AsyncClient(
        transport=ASGITransport(app=app),
        base_url="http://testserver",
    ) as client:
        response = await client.get("/healthz")
        metrics_response = await client.get("/metrics")

    assert response.status_code == 200
    assert response.json()["service"] == "api-gateway"
    assert "x-request-id" in response.headers
    assert metrics_response.status_code == 200
    assert "aegis_http_requests_total" in metrics_response.text


@pytest.mark.anyio
async def test_retrieval_service_readyz() -> None:
    app = create_retrieval_service(RetrievalServiceSettings(enable_tracing=False))

    async with app.router.lifespan_context(app), AsyncClient(
        transport=ASGITransport(app=app),
        base_url="http://testserver",
    ) as client:
        response = await client.get("/readyz")

    assert response.status_code == 200
    assert response.json()["status"] == "ready"


@pytest.mark.anyio
async def test_evaluation_service_healthz() -> None:
    app = create_evaluation_service(EvaluationServiceSettings(enable_tracing=False))

    async with app.router.lifespan_context(app), AsyncClient(
        transport=ASGITransport(app=app),
        base_url="http://testserver",
    ) as client:
        response = await client.get("/healthz")

    assert response.status_code == 200
    assert response.json()["service"] == "evaluation-service"
