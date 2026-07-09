# Architecture

## System Overview

```
┌─────────────────────────────────────────────────────────────────────┐
│                          USER / CLIENT                              │
│                    (Web App, API, Slack Bot)                        │
└──────────────────────────────┬──────────────────────────────────────┘
                               │ HTTP/REST
                               ▼
┌─────────────────────────────────────────────────────────────────────┐
│                        API GATEWAY / LB                             │
│                  (Rate Limiting, Auth, TLS)                         │
└──────────────────────────────┬──────────────────────────────────────┘
                               │
                               ▼
┌─────────────────────────────────────────────────────────────────────┐
│                      RAG SERVICE (FastAPI)                          │
│  ┌───────────┐  ┌───────────┐  ┌───────────┐  ┌───────────┐       │
│  │  Input     │→│ Retrieval  │→│ Generation │→│ Evaluation │       │
│  │ Preprocess │  │  (Hybrid)  │  │   (LLM)   │  │  (Judge)   │       │
│  └───────────┘  └───────────┘  └───────────┘  └───────────┘       │
│       │              │              │              │                │
│       ▼              ▼              ▼              ▼                │
│  ┌─────────┐   ┌──────────┐   ┌──────────┐   ┌──────────┐        │
│  │  Safety  │   │  Vector   │   │  LLM     │   │  Eval    │        │
│  │ Scanner  │   │  Store    │   │ Provider │   │  Store   │        │
│  └─────────┘   └──────────┘   └──────────┘   └──────────┘        │
└──────────────────────────────┬──────────────────────────────────────┘
                               │
        ┌──────────────────────┼──────────────────────┐
        ▼                      ▼                      ▼
┌──────────────┐    ┌──────────────────┐    ┌──────────────┐
│  PostgreSQL   │    │  LLM Providers   │    │    Redis      │
│  + pgvector   │    │  (OpenAI / etc)  │    │  (Cache +     │
│  (Vectors +   │    │                  │    │   State)      │
│   Metadata)   │    └──────────────────┘    └──────────────┘
└──────────────┘
        │
        ▼
┌─────────────────────────────────────────────────────────────────────┐
│                     OBSERVABILITY STACK                             │
│  ┌───────────┐  ┌───────────┐  ┌───────────┐  ┌───────────┐       │
│  │  OpenTel   │→│ Collector  │→│ Prometheus │→│  Grafana   │       │
│  │ (Traces)   │  │  (OTLP)   │  │ (Metrics)  │  │(Dashboards)│       │
│  └───────────┘  └───────────┘  └───────────┘  └───────────┘       │
│                      │                                              │
│                      ▼                                              │
│              ┌──────────────┐                                       │
│              │  Audit Log   │                                       │
│              │  (Immutable) │                                       │
│              └──────────────┘                                       │
└─────────────────────────────────────────────────────────────────────┘
```

## Data Flow

```
1. User sends query
   │
2. API receives request → assigns request_id → starts timer
   │
3. Input Preprocessing
   ├── PII detection (input)
   ├── Injection detection
   ├── Content classification
   └── Input validation
   │
4. Retrieval
   ├── Generate query embedding
   ├── Hybrid search (dense vector + sparse BM25)
   ├── Rerank top-k results
   └── Return ranked chunks with scores
   │
5. Generation
   ├── Construct prompt (system + context + query)
   ├── Call LLM with grounding instructions
   ├── Parse structured JSON response
   └── Extract citations
   │
6. Evaluation (async where possible)
   ├── Faithfulness check (LLM-as-judge)
   ├── Safety scan (output)
   ├── Schema validation
   └── Quality gate check
   │
7. Postprocessing
   ├── PII redaction (output)
   ├── Citation resolution
   ├── Response formatting
   └── Cache storage
   │
8. Logging
   ├── Audit log (immutable)
   ├── Trace emission (OpenTelemetry)
   ├── Metrics emission
   └── Cost calculation
   │
9. Response returned to user
```

## Component Inventory

| Component | Technology | Purpose |
|-----------|-----------|---------|
| API Server | FastAPI + Uvicorn | HTTP API, request handling |
| Vector Store | PostgreSQL + pgvector | Document embeddings, metadata |
| Cache | Redis | Response caching, session state |
| LLM Provider | OpenAI / Anthropic / Self-hosted | Text generation |
| Embedding Model | text-embedding-3-large | Query/document embedding |
| Reranker | Cohere rerank-v3 | Result reranking |
| Safety Model | Llama Guard 4 | Content safety classification |
| Telemetry | OpenTelemetry | Distributed tracing |
| Metrics | Prometheus | Time-series metrics |
| Dashboards | Grafana | Operational dashboards |
| CI/CD | GitHub Actions | Automated pipeline |
| Container | Docker + Kubernetes | Deployment |

## Security Boundaries

```
┌─ Internet (Untrusted) ─────────────────────────────────┐
│                                                        │
│  ┌─ DMZ ──────────────────────────────────────────┐   │
│  │  API Gateway (TLS termination, rate limiting)   │   │
│  └─────────────────────┬──────────────────────────┘   │
│                        │                               │
│  ┌─ Application ───────┼──────────────────────────┐   │
│  │  RAG Service        │                           │   │
│  │  ├── Input safety scanner                       │   │
│  │  ├── Injection detection                        │   │
│  │  └── Output safety scanner                      │   │
│  └─────────────────────┼──────────────────────────┘   │
│                        │                               │
│  ┌─ Data ──────────────┼──────────────────────────┐   │
│  │  PostgreSQL (encrypted at rest)                 │   │
│  │  Redis (in-memory, no persistence by default)   │   │
│  │  Audit logs (immutable, encrypted)              │   │
│  └────────────────────────────────────────────────┘   │
└────────────────────────────────────────────────────────┘
```
