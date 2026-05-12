from __future__ import annotations

from typing import Protocol

from aegis.schemas import RetrievalResult


class Reranker(Protocol):
    async def rerank(self, query: str, results: list[RetrievalResult]) -> list[RetrievalResult]: ...
