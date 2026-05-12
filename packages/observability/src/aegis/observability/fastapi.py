from __future__ import annotations

from aegis.core import BaseServiceSettings
from aegis.observability.logging import (
    bind_request_id,
    bind_service_name,
    configure_logging,
    generate_request_id,
    get_logger,
    reset_request_id,
    reset_service_name,
)
from aegis.observability.metrics import PrometheusMiddleware, install_metrics_route
from aegis.observability.tracing import configure_tracing, instrument_fastapi
from fastapi import FastAPI, Request, Response
from starlette.middleware.base import BaseHTTPMiddleware, RequestResponseEndpoint


class RequestContextMiddleware(BaseHTTPMiddleware):
    async def dispatch(self, request: Request, call_next: RequestResponseEndpoint) -> Response:
        request_id = request.headers.get("x-request-id", generate_request_id())
        request_token = bind_request_id(request_id)
        service_token = bind_service_name(str(request.app.state.service_name))
        try:
            response = await call_next(request)
        finally:
            reset_request_id(request_token)
            reset_service_name(service_token)
        response.headers["x-request-id"] = request_id
        return response


def install_fastapi_observability(app: FastAPI, settings: BaseServiceSettings) -> None:
    configure_logging(
        service_name=settings.service_name,
        environment=settings.environment,
        level=settings.log_level,
    )
    configure_tracing(
        service_name=settings.service_name,
        environment=settings.environment,
        endpoint=settings.otel_exporter_otlp_endpoint,
        enabled=settings.enable_tracing,
    )
    app.state.service_name = settings.service_name
    app.add_middleware(RequestContextMiddleware)
    if settings.enable_metrics:
        app.add_middleware(PrometheusMiddleware, service_name=settings.service_name)
        install_metrics_route(app, settings.metrics_path)
    instrument_fastapi(app, excluded_urls=["/healthz", "/readyz", settings.metrics_path])
    get_logger(__name__).info("fastapi_observability_initialized")
