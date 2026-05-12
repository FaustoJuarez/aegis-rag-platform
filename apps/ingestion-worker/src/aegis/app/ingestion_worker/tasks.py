from __future__ import annotations

from typing import Any

from celery import Celery


def register_tasks(celery_app: Celery) -> None:
    @celery_app.task(name="aegis.ingestion.noop", bind=True)  # type: ignore[untyped-decorator]
    def noop(self: Any, payload: dict[str, Any] | None = None) -> dict[str, str]:
        return {
            "status": "accepted",
            "task": self.name,
            "payload_keys": str(sorted((payload or {}).keys())),
        }
