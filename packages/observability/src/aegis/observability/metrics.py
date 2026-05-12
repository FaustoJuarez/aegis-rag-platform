from __future__ import annotations

from time import perf_counter

from fastapi import FastAPI, Request, Response
from prometheus_client import (
    CONTENT_TYPE_LATEST,
    Counter,
    Histogram,
    generate_latest,
)
from starlette.middleware.base import BaseHTTPMiddleware, RequestResponseEndpoint
from starlette.types import ASGIApp

REQUEST_COUNTER = Counter(
    "aegis_http_requests_total",
    "Total HTTP requests handled by an AEGIS service.",
    ["service", "method", "path", "status_code"],
)
REQUEST_LATENCY = Histogram(
    "aegis_http_request_duration_seconds",
    "Latency for HTTP requests handled by an AEGIS service.",
    ["service", "method", "path"],
)


class PrometheusMiddleware(BaseHTTPMiddleware):
    def __init__(self, app: ASGIApp, service_name: str) -> None:
        super().__init__(app)
        self.service_name = service_name

    async def dispatch(self, request: Request, call_next: RequestResponseEndpoint) -> Response:
        start_time = perf_counter()
        response = await call_next(request)
        duration = perf_counter() - start_time
        path = request.url.path
        REQUEST_COUNTER.labels(
            service=self.service_name,
            method=request.method,
            path=path,
            status_code=str(response.status_code),
        ).inc()
        REQUEST_LATENCY.labels(
            service=self.service_name,
            method=request.method,
            path=path,
        ).observe(duration)
        return response


def render_metrics() -> Response:
    return Response(generate_latest(), media_type=CONTENT_TYPE_LATEST)


def install_metrics_route(app: FastAPI, metrics_path: str) -> None:
    async def metrics() -> Response:
        return render_metrics()

    app.add_api_route(metrics_path, metrics, methods=["GET"], include_in_schema=False)
