from __future__ import annotations

from datetime import datetime
from uuid import UUID

from pydantic import BaseModel, ConfigDict


class Document(BaseModel):
    model_config = ConfigDict(frozen=True)

    id: UUID
    source_type: str
    source_uri: str
    content: str
    metadata: dict[str, str | int | float | bool | None]
    created_at: datetime


class Chunk(BaseModel):
    model_config = ConfigDict(frozen=True)

    id: UUID
    document_id: UUID
    text: str
    embedding: list[float]
    metadata: dict[str, str | int | float | bool | None]
    chunk_index: int
    token_count: int


class RetrievalResult(BaseModel):
    model_config = ConfigDict(frozen=True)

    chunk_id: UUID
    score: float
    rerank_score: float | None
    text: str
    metadata: dict[str, str | int | float | bool | None]
