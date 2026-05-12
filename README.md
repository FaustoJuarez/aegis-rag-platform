# AEGIS RAG Platform

Production-grade Retrieval Augmented Generation (RAG) infrastructure platform designed for scalable AI systems.

AEGIS is an architecture-first AI infrastructure project focused on:

* hybrid retrieval systems
* observability-first engineering
* evaluation-driven development
* modular clean architecture
* scalable ingestion pipelines
* benchmarkable retrieval workflows
* production-grade infrastructure

---

# Vision

AEGIS is designed to resemble a real-world AI infrastructure platform rather than a demo chatbot application.

The goal of the platform is to provide:

* scalable document ingestion
* hybrid retrieval orchestration
* reranking pipelines
* context optimization
* evaluation frameworks
* observability tooling
* extensible provider abstractions

The repository intentionally prioritizes:

* architecture quality
* engineering standards
* protocol-oriented design
* infrastructure reliability
* testability
* scalability

---

# Current Status

## Phase 1 — Foundation Bootstrap ✅

Completed:

* architecture-first monorepo foundation
* uv workspace setup
* typed configuration system
* clean architecture boundaries
* namespace package structure
* FastAPI application shells
* Celery worker shell
* Docker Compose infrastructure
* PostgreSQL + pgvector setup
* Redis setup
* Prometheus setup
* Grafana setup
* OpenTelemetry bootstrap
* CI/CD foundation
* import-boundary enforcement
* protocol-oriented package structure
* structured logging
* metrics and tracing bootstrap

---

# Planned Phases

## Phase 2 — Contracts & Domain Skeletons

* strongly typed domain schemas
* protocol interfaces
* orchestration skeletons
* repository abstractions
* adapter contracts
* dependency validation

---

## Phase 3 — Retrieval Infrastructure

* dense retrieval
* BM25 retrieval
* hybrid retrieval
* retrieval orchestration
* vector indexing
* retrieval fusion

---

## Phase 4 — Reranking & Context Optimization

* cross-encoder reranking
* context compression
* deduplication
* token-aware optimization
* semantic filtering

---

## Phase 5 — Evaluation Framework

* benchmark runners
* precision@k
* recall@k
* MRR
* groundedness metrics
* hallucination metrics
* experiment tracking

---

## Phase 6 — Advanced Retrieval Research

* query decomposition
* semantic caching
* adaptive chunking
* parent-child retrieval
* multi-stage retrieval
* graph-enhanced retrieval

---

# High-Level Architecture

```text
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
```

---

# Ingestion Pipeline

```text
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
```

---

# Retrieval Pipeline

```text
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
```

---

# Repository Structure

```text
aegis-rag-platform/

├── AGENTS.md
├── apps/
├── packages/
├── infrastructure/
├── evaluations/
├── tests/
├── docs/
├── scripts/
└── notebooks/
```

---

# Monorepo Architecture

## apps/

Application entrypoints and deployable services.

### api-gateway/

* request validation
* routing
* auth layer
* serialization
* metrics endpoints

### retrieval-service/

* retrieval orchestration
* hybrid retrieval workflows
* reranking coordination

### evaluation-service/

* benchmark orchestration
* evaluation execution
* metrics aggregation

### ingestion-worker/

* async ingestion jobs
* OCR workflows
* embedding generation
* document processing

---

## packages/

Shared domain and infrastructure packages.

### core/

* shared types
* configuration
* domain primitives
* errors

### schemas/

* Pydantic v2 contracts
* request/response schemas
* serialization models

### ingestion/

* loaders
* OCR interfaces
* chunking strategies
* cleaning contracts

### retrieval/

* retrievers
* fusion strategies
* query expansion
* context optimization

### embeddings/

* embedding provider abstractions
* provider contracts

### reranking/

* reranker interfaces
* reranking orchestration

### evaluation/

* benchmark contracts
* evaluation protocols
* metrics interfaces

### observability/

* structured logging
* metrics
* tracing
* telemetry setup

### infrastructure/

* PostgreSQL adapters
* Redis adapters
* pgvector adapters
* Celery adapters
* provider integrations

---

# Technology Stack

## Backend

* Python 3.12
* FastAPI
* Pydantic v2
* SQLAlchemy 2

---

## Infrastructure

* PostgreSQL
* pgvector
* Redis
* Celery
* Docker Compose

---

## Observability

* Prometheus
* Grafana
* OpenTelemetry

---

## AI Stack

Planned:

* OpenAI embeddings
* BGE embeddings
* sentence-transformers
* Cohere reranking
* hybrid retrieval systems

---

## Tooling

* uv
* Ruff
* mypy
* pytest
* pre-commit
* GitHub Actions

---

# Engineering Principles

AEGIS follows:

* clean architecture
* dependency inversion
* protocol-oriented design
* framework isolation
* provider abstraction
* observability-first engineering
* evaluation-driven development
* asynchronous processing

---

# Observability

The platform is designed with observability as a first-class concern.

Supported:

* structured JSON logging
* distributed tracing
* Prometheus metrics
* OpenTelemetry instrumentation
* Grafana dashboards
* latency monitoring
* health/readiness endpoints

---

# Testing Strategy

The repository includes:

* unit tests
* integration tests
* import-boundary tests
* startup tests
* observability validation
* schema validation
* CI enforcement

---

# CI/CD

GitHub Actions validates:

* Ruff linting
* mypy strict mode
* pytest
* import-boundary enforcement
* Docker Compose smoke validation

---

# Development Philosophy

AEGIS intentionally avoids:

* monolithic architecture
* framework-coupled business logic
* hardcoded providers
* hidden global state
* untyped data flows
* notebook-centric architecture

The platform is designed to behave like a real AI infrastructure codebase.

---

# Local Development

## Clone Repository

```bash
git clone git@github-personal:FaustoJuarez/aegis-rag-platform.git
cd aegis-rag-platform
```

---

## Install Dependencies

```bash
uv sync --all-packages --group dev
```

---

## Start Infrastructure

```bash
docker compose up -d
```

---

## Run Tests

```bash
uv run pytest
```

---

## Run Linting

```bash
uv run ruff check .
```

---

## Run Type Checking

```bash
uv run mypy .
```

---

# Documentation

Additional documentation lives under:

```text
docs/
├── architecture/
├── contracts/
├── standards/
├── diagrams/
├── rfcs/
├── api/
└── runbooks/
```

---

# Repository Goals

This repository is intended to demonstrate:

* AI infrastructure engineering
* scalable backend architecture
* retrieval system design
* evaluation methodology
* observability-first systems
* production-grade Python engineering
* platform engineering practices

---

# License

MIT License

