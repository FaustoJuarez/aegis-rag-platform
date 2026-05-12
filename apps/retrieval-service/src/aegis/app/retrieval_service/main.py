from __future__ import annotations

import uvicorn
from aegis.app.retrieval_service.factory import create_app
from aegis.core import RetrievalServiceSettings


def run() -> None:
    settings = RetrievalServiceSettings()
    uvicorn.run(create_app(settings), host=settings.host, port=settings.port)
