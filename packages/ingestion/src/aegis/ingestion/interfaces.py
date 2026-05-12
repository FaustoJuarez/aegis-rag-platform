from __future__ import annotations

from typing import Protocol

from aegis.schemas import Chunk, Document


class Loader(Protocol):
    async def load(self, source_uri: str) -> Document: ...


class OCRExtractor(Protocol):
    async def extract(self, document: Document) -> Document: ...


class Cleaner(Protocol):
    def clean(self, document: Document) -> Document: ...


class ChunkingStrategy(Protocol):
    def chunk(self, document: Document) -> list[Chunk]: ...


class MetadataExtractor(Protocol):
    def extract(self, document: Document) -> dict[str, str | int | float | bool | None]: ...
