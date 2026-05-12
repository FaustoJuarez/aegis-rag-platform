from __future__ import annotations

import uvicorn
from aegis.app.api_gateway.factory import create_app
from aegis.core import ApiGatewaySettings


def run() -> None:
    settings = ApiGatewaySettings()
    uvicorn.run(create_app(settings), host=settings.host, port=settings.port)
