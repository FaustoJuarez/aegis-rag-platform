from __future__ import annotations

from typing import Protocol

from aegis.schemas import RetrievalResult


class Retriever(Protocol):
    async def retrieve(self, query: str, top_k: int) -> list[RetrievalResult]: ...


class QueryExpander(Protocol):
    async def expand(self, query: str) -> list[str]: ...


class FusionStrategy(Protocol):
    def fuse(self, results: list[list[RetrievalResult]]) -> list[RetrievalResult]: ...


class ContextCompressor(Protocol):
    async def compress(
        self,
        query: str,
        results: list[RetrievalResult],
    ) -> list[RetrievalResult]: ...
