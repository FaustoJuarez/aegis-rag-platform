from __future__ import annotations

from aegis.app.ingestion_worker.factory import create_celery_app
from aegis.core import IngestionWorkerSettings


def test_worker_factory_registers_noop_task() -> None:
    settings = IngestionWorkerSettings(enable_tracing=False)

    celery_app = create_celery_app(settings)

    assert celery_app.main == "ingestion-worker"
    assert "aegis.ingestion.noop" in celery_app.tasks
