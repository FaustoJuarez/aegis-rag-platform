from __future__ import annotations

import uvicorn
from aegis.app.evaluation_service.factory import create_app
from aegis.core import EvaluationServiceSettings


def run() -> None:
    settings = EvaluationServiceSettings()
    uvicorn.run(create_app(settings), host=settings.host, port=settings.port)
