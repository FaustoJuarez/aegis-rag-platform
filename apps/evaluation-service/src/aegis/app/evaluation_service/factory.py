from __future__ import annotations

from collections.abc import AsyncIterator
from contextlib import asynccontextmanager

from aegis.core import EvaluationServiceSettings
from aegis.observability import get_logger, install_fastapi_observability
from aegis.schemas import HealthStatus
from fastapi import FastAPI


@asynccontextmanager
async def lifespan(app: FastAPI) -> AsyncIterator[None]:
    get_logger(__name__).info("evaluation_service_startup")
    yield
    get_logger(__name__).info("evaluation_service_shutdown")


def create_app(settings: EvaluationServiceSettings | None = None) -> FastAPI:
    resolved_settings = settings or EvaluationServiceSettings()
    app = FastAPI(
        title="AEGIS Evaluation Service",
        version="0.1.0",
        lifespan=lifespan,
    )
    app.state.settings = resolved_settings
    install_fastapi_observability(app, resolved_settings)

    @app.get("/healthz", response_model=HealthStatus)
    async def healthz() -> HealthStatus:
        return HealthStatus(
            status="ok",
            service=resolved_settings.service_name,
            environment=resolved_settings.environment,
        )

    @app.get("/readyz", response_model=HealthStatus)
    async def readyz() -> HealthStatus:
        return HealthStatus(
            status="ready",
            service=resolved_settings.service_name,
            environment=resolved_settings.environment,
        )

    return app
