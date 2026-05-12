# AGENTS.md

# AEGIS RAG Platform — AGENTS.md

## Project Vision

AEGIS is a production-grade Retrieval Augmented Generation infrastructure platform designed for scalable AI systems.

The platform is focused on:

* retrieval quality
* modularity
* observability
* evaluation-driven development
* infrastructure-grade reliability
* extensibility
* reproducibility

This repository must resemble a real AI infrastructure startup codebase.

This project is NOT:

* a chatbot demo
* a tutorial project
* a monolithic LangChain wrapper
* a notebook-based prototype

---

# Engineering Principles

All implementations must prioritize:

* explicit interfaces
* dependency inversion
* testability
* asynchronous processing
* provider abstraction
* framework isolation
* reproducibility

Avoid:

* tightly coupled services
* framework-dependent business logic
* god classes/services
* hidden side effects
* hardcoded providers
* business logic inside API routers
* untyped data flows

---

# High-Level Architecture

Client
↓
API Gateway
↓
Orchestration Layer
↓
Retrieval Services
↓
Embedding Providers
↓
Vector Store / Metadata Store
↓
LLM Providers

---

# Ingestion Pipeline

Document
↓
Loader
↓
OCR
↓
Cleaning
↓
Chunking
↓
Embedding Generation
↓
Vector Storage
↓
Metadata Indexing

---

# Retrieval Pipeline

Query
↓
Normalization
↓
Expansion
↓
Hybrid Retrieval
↓
Fusion
↓
Re-ranking
↓
Context Compression
↓
Prompt Assembly
↓
Generation

---

# Bounded Contexts

## Ingestion Domain

Responsibilities:

* document loading
* OCR extraction
* text normalization
* cleaning
* chunk generation
* metadata extraction

Constraints:

* ingestion logic must not depend on retrieval logic
* chunking strategies must be pluggable
* loaders must implement protocol interfaces

---

## Retrieval Domain

Responsibilities:

* vector retrieval
* BM25 retrieval
* hybrid fusion
* reranking
* query expansion
* context optimization

Constraints:

* retrieval providers must be abstracted
* retrieval orchestration must be independent of LLM providers
* rerankers must be swappable

---

## Evaluation Domain

Responsibilities:

* benchmark execution
* retrieval metrics
* hallucination analysis
* experiment tracking
* regression evaluation

Constraints:

* evaluation datasets must be versioned
* evaluations must be reproducible
* benchmark runs must be traceable

---

## Infrastructure Domain

Responsibilities:

* queues
* cache
* observability
* metrics
* tracing
* persistence
* deployment

Constraints:

* infrastructure code must remain isolated from domain logic
* services must expose health checks
* all services must emit structured logs

---

# Repository Structure

apps/
packages/
infrastructure/
evaluations/
tests/
docs/
scripts/

---

# Core Contracts

## Document

```python
class Document(BaseModel):
    id: UUID
    source_type: str
    source_uri: str
    content: str
    metadata: dict[str, Any]
    created_at: datetime
```

## Chunk

```python
class Chunk(BaseModel):
    id: UUID
    document_id: UUID
    text: str
    embedding: list[float]
    metadata: dict[str, Any]
    chunk_index: int
    token_count: int
```

## RetrievalResult

```python
class RetrievalResult(BaseModel):
    chunk_id: UUID
    score: float
    rerank_score: float | None
    text: str
    metadata: dict[str, Any]
```

---

# Core Interfaces

## Embedding Provider

```python
class EmbeddingProvider(Protocol):
    async def embed(
        self,
        texts: list[str]
    ) -> list[list[float]]:
        ...
```

## Retriever

```python
class Retriever(Protocol):
    async def retrieve(
        self,
        query: str,
        top_k: int
    ) -> list[RetrievalResult]:
        ...
```

## Chunking Strategy

```python
class ChunkingStrategy(Protocol):
    def chunk(
        self,
        document: Document
    ) -> list[Chunk]:
        ...
```

## Reranker

```python
class Reranker(Protocol):
    async def rerank(
        self,
        query: str,
        results: list[RetrievalResult]
    ) -> list[RetrievalResult]:
        ...
```

---

# Engineering Constraints

## Architecture Rules

* Business logic MUST NOT exist inside FastAPI routers.
* Routers must only orchestrate request/response handling.
* Domain services must remain framework agnostic.
* Infrastructure adapters must implement domain interfaces.
* All provider integrations must be abstracted behind protocols.

---

## Dependency Rules

Allowed dependency direction:

apps → domain → interfaces → infrastructure

Forbidden:

* infrastructure importing API routers
* retrieval importing ingestion internals
* evaluation mutating production retrieval state

---

## Async Rules

The following operations MUST be asynchronous:

* ingestion
* embedding generation
* reranking
* evaluation jobs

Use Celery workers for background processing.

---

## Observability Rules

All services must emit:

* structured JSON logs
* traces
* metrics

All critical operations must expose latency metrics.

---

# Testing Rules

Every domain service must include:

* unit tests
* integration tests
* failure case tests

Critical retrieval flows must include benchmark validation.

---

# Code Quality Rules

Mandatory:

* type hints
* mypy compatibility
* Ruff linting
* protocol-driven abstractions
* dependency injection

Forbidden:

* singleton global state
* hardcoded providers
* hidden environment access
* circular dependencies

---

# Infrastructure Stack

Backend:

* FastAPI
* Pydantic v2
* SQLAlchemy 2

Infrastructure:

* PostgreSQL
* pgvector
* Redis
* Celery

AI:

* sentence-transformers
* OpenAI
* BGE embeddings
* Cohere rerank

Observability:

* Prometheus
* Grafana
* OpenTelemetry

Quality:

* Ruff
* mypy
* pytest
* pre-commit

---

# Evaluation Requirements

The system must support:

* precision@k
* recall@k
* MRR
* groundedness
* hallucination metrics
* experiment tracking

Supported benchmark datasets:

* HotpotQA
* FiQA
* PubMedQA

---

# Definition of Done

A feature is considered complete only if:

* contracts are defined
* tests exist
* metrics are exposed
* logs are structured
* tracing is implemented
* documentation is updated
* the implementation is modular
* providers are abstracted
* the implementation is benchmarkable

---

# Anti-Patterns

Forbidden:

* monolithic services
* hidden state
* business logic in routers
* direct provider coupling
* untyped payloads
* framework leakage into domain logic
* hardcoded prompts/configurations
* synchronous long-running ingestion flows
