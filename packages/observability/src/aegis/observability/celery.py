from __future__ import annotations

from collections.abc import Mapping
from contextvars import Token
from typing import Any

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
from aegis.observability.tracing import configure_tracing
from celery import Celery
from celery.signals import task_postrun, task_prerun

_task_request_tokens: dict[str, tuple[Token[str | None], Token[str | None]]] = {}


def _extract_request_id(headers: Mapping[str, Any] | None) -> str:
    if headers is None:
        return generate_request_id()
    raw_request_id = headers.get("x-request-id")
    if isinstance(raw_request_id, str) and raw_request_id:
        return raw_request_id
    return generate_request_id()


def configure_celery_observability(celery_app: Celery, settings: BaseServiceSettings) -> None:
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
    celery_app.conf.worker_hijack_root_logger = False
    get_logger(__name__).info("celery_observability_initialized")


@task_prerun.connect  # type: ignore[untyped-decorator]
def _on_task_prerun(task_id: str | None, task: Any, **_: Any) -> None:
    headers = getattr(getattr(task, "request", None), "headers", None)
    request_token = bind_request_id(_extract_request_id(headers))
    service_token = bind_service_name(str(task.name))
    if task_id is not None:
        _task_request_tokens[task_id] = (request_token, service_token)
    get_logger(__name__).info("celery_task_started")


@task_postrun.connect  # type: ignore[untyped-decorator]
def _on_task_postrun(task_id: str | None, task: Any, **_: Any) -> None:
    tokens = _task_request_tokens.pop(task_id, None) if task_id is not None else None
    if tokens is not None:
        request_token, service_token = tokens
        reset_request_id(request_token)
        reset_service_name(service_token)
    get_logger(__name__).info("celery_task_finished")
