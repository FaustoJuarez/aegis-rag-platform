from __future__ import annotations

from aegis.app.ingestion_worker.tasks import register_tasks
from aegis.core import IngestionWorkerSettings
from aegis.observability import configure_celery_observability
from celery import Celery


def create_celery_app(settings: IngestionWorkerSettings | None = None) -> Celery:
    resolved_settings = settings or IngestionWorkerSettings()
    celery_app = Celery(
        resolved_settings.service_name,
        broker=resolved_settings.celery_broker_url,
        backend=resolved_settings.celery_result_backend,
    )
    celery_app.conf.update(
        accept_content=["json"],
        enable_utc=True,
        result_serializer="json",
        task_default_queue="ingestion",
        task_serializer="json",
        timezone="UTC",
        worker_hijack_root_logger=False,
    )
    configure_celery_observability(celery_app, resolved_settings)
    register_tasks(celery_app)
    return celery_app
