from __future__ import annotations

from aegis.app.ingestion_worker.factory import create_celery_app

celery_app = create_celery_app()


def main() -> None:
    _ = celery_app
