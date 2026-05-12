# docs/architecture/high-level-architecture.md

# High-Level Architecture

## System Architecture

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

# Components

## API Gateway

Responsibilities:

* request validation
* authentication
* routing
* rate limiting
* response serialization

Constraints:

* no business logic
* orchestration only

---

## Orchestration Layer

Responsibilities:

* workflow coordination
* retrieval orchestration
* provider coordination
* context assembly

Constraints:

* provider agnostic
* retrieval agnostic

---

## Ingestion Workers

Responsibilities:

* document parsing
* OCR processing
* cleaning
* chunking
* embedding generation

Constraints:

* asynchronous processing
* idempotent jobs

---

## Retrieval Services

Responsibilities:

* vector search
* BM25 retrieval
* hybrid fusion
* reranking
* context optimization

Constraints:

* swappable providers
* benchmarkable retrieval

---

## Evaluation Service

Responsibilities:

* benchmark execution
* metric generation
* experiment tracking
* regression validation

Constraints:

* reproducibility
* dataset versioning

---

# Infrastructure

## Database

* PostgreSQL
* pgvector

---

## Cache

* Redis

---

## Queue

* Celery

---

## Observability

* Prometheus
* Grafana
* OpenTelemetry

---

## Deployment

* Docker Compose

---

# Architectural Principles

## Modularity

Services must remain isolated and independently replaceable.

---

## Abstraction

All providers must be abstracted behind interfaces.

---

## Observability

All critical flows must emit:

* metrics
* traces
* structured logs

---

## Scalability

The system must support:

* worker scaling
* retrieval scaling
* ingestion scaling
* evaluation scaling
