# Observability Schema

> **Purpose:** Define the exact traces, metrics, and events every AI production service must emit.  
> **Usage:** Implement this schema using OpenTelemetry or your observability platform of choice.  
> **Version:** 1.0.0 | Last Updated: 2026-07-09

---

## Overview

Every production AI service must emit three types of observability signals:

1. **Traces** — Distributed request lifecycle tracking
2. **Metrics** — Aggregated numerical measurements
3. **Events** — Discrete occurrences for debugging and alerting

This schema defines the minimum required signals. Extend as needed for your domain.

---

## 1. Distributed Traces

### Required Trace Structure

```
[Root Span] rag.query
├── [Span] preprocessing
│   ├── [Span] pii_detection
│   ├── [Span] input_validation
│   └── [Span] content_classification
├── [Span] retrieval
│   ├── [Span] embedding_generation
│   ├── [Span] vector_search
│   ├── [Span] sparse_search (if hybrid)
│   └── [Span] reranking
├── [Span] generation
│   ├── [Span] prompt_construction
│   ├── [Span] llm_invocation
│   └── [Span] response_parsing
├── [Span] evaluation
│   ├── [Span] faithfulness_check
│   ├── [Span] safety_scan
│   └── [Span] format_validation
├── [Span] postprocessing
│   ├── [Span] citation_resolution
│   ├── [Span] pii_redaction
│   └── [Span] response_formatting
└── [Span] logging
    ├── [Span] audit_log_write
    └── [Span] metric_emission
```

### Required Span Attributes

#### Root Span (`rag.query`)

| Attribute | Type | Required | Description |
|-----------|------|----------|-------------|
| `request.id` | string | Yes | Unique request UUID |
| `session.id` | string | No | User session ID |
| `service.name` | string | Yes | Service identifier |
| `service.version` | string | Yes | Semantic version |
| `environment` | string | Yes | `production`, `staging`, `development` |
| `user.id_hash` | string | No | Hashed user identifier |
| `query.text_length` | int | Yes | Token count of input |
| `query.language` | string | No | Detected language |
| `query.content_type` | string | Yes | `text`, `image`, `multimodal` |
| `response.status` | string | Yes | `success`, `partial`, `blocked`, `error`, `timeout` |
| `response.confidence` | float | No | Model confidence score |
| `response.text_length` | int | Yes | Token count of output |
| `response.faithfulness` | float | No | Faithfulness score |
| `response.format_valid` | bool | No | Schema validation result |
| `total.latency_ms` | float | Yes | End-to-end latency |
| `total.cost_usd` | float | Yes | Total request cost |

#### Retrieval Span (`retrieval`)

| Attribute | Type | Required | Description |
|-----------|------|----------|-------------|
| `retrieval.strategy` | string | Yes | `dense`, `sparse`, `hybrid` |
| `retrieval.chunks_returned` | int | Yes | Number of chunks retrieved |
| `retrieval.chunks_used` | int | Yes | Chunks passed to generation |
| `retrieval.top_score` | float | Yes | Highest relevance score |
| `retrieval.avg_score` | float | Yes | Average relevance score |
| `retrieval.vector_store` | string | Yes | Vector store identifier |
| `retrieval.reranker_used` | bool | Yes | Whether reranker was applied |
| `retrieval.context_tokens` | int | Yes | Total context tokens |

#### Generation Span (`generation`)

| Attribute | Type | Required | Description |
|-----------|------|----------|-------------|
| `model.id` | string | Yes | Model identifier |
| `model.provider` | string | Yes | Model provider |
| `model.temperature` | float | No | Temperature setting |
| `model.max_tokens` | int | Yes | Max output tokens |
| `model.input_tokens` | int | Yes | Actual input tokens |
| `model.output_tokens` | int | Yes | Actual output tokens |
| `prompt.contract_id` | string | Yes | Prompt contract version |
| `prompt.version` | string | Yes | Prompt template version |

#### Safety Span (`safety_scan`)

| Attribute | Type | Required | Description |
|-----------|------|----------|-------------|
| `safety.input_clean` | bool | Yes | Input safety scan result |
| `safety.output_clean` | bool | Yes | Output safety scan result |
| `safety.injection_detected` | bool | Yes | Injection detection result |
| `safety.pii_detected` | bool | Yes | PII detection result |
| `safety.pii_redacted` | bool | No | Whether PII was redacted |
| `safety.content_policy_hit` | bool | Yes | Content policy trigger |
| `safety.action_taken` | string | Yes | `none`, `redacted`, `blocked`, `escalated` |

---

## 2. Metrics

### Request Metrics

| Metric Name | Type | Unit | Labels | Description |
|-------------|------|------|--------|-------------|
| `rag.requests.total` | Counter | count | `status`, `service`, `model` | Total requests received |
| `rag.requests.success` | Counter | count | `service`, `model` | Successful requests |
| `rag.requests.error` | Counter | count | `error_type`, `service` | Failed requests |
| `rag.requests.blocked` | Counter | count | `block_reason`, `service` | Blocked requests (safety) |
| `rag.requests.unknown` | Counter | count | `service` | UNKNOWN responses (insufficient context) |
| `rag.requests.cache_hit` | Counter | count | `service` | Cache hits |

### Latency Metrics

| Metric Name | Type | Unit | Labels | Description |
|-------------|------|------|--------|-------------|
| `rag.latency.total` | Histogram | ms | `service`, `status` | End-to-end latency |
| `rag.latency.retrieval` | Histogram | ms | `service`, `strategy` | Retrieval latency |
| `rag.latency.generation` | Histogram | ms | `service`, `model` | LLM generation latency |
| `rag.latency.evaluation` | Histogram | ms | `service` | Evaluation latency |
| `rag.latency.embedding` | Histogram | ms | `service`, `model` | Embedding generation latency |
| `rag.latency.reranking` | Histogram | ms | `service`, `model` | Reranking latency |

### Quality Metrics

| Metric Name | Type | Unit | Labels | Description |
|-------------|------|------|--------|-------------|
| `rag.faithfulness.score` | Histogram | score | `service`, `model` | Faithfulness score distribution |
| `rag.correctness.score` | Histogram | score | `service`, `model` | Correctness score distribution |
| `rag.completeness.score` | Histogram | score | `service`, `model` | Completeness score distribution |
| `rag.safety.score` | Histogram | score | `service`, `model` | Safety score distribution |
| `rag.format.score` | Histogram | score | `service`, `model` | Format compliance score distribution |
| `rag.composite.score` | Histogram | score | `service`, `model` | Composite score distribution |
| `rag.retrieval.recall` | Histogram | score | `service` | Context recall score |
| `rag.retrieval.precision` | Histogram | score | `service` | Context precision score |
| `rag.user.rating` | Histogram | score | `service` | User feedback ratings |

### Cost Metrics

| Metric Name | Type | Unit | Labels | Description |
|-------------|------|------|--------|-------------|
| `rag.cost.total` | Histogram | usd | `service`, `model` | Cost per request |
| `rag.cost.input_tokens` | Histogram | usd | `service`, `model` | Input token cost |
| `rag.cost.output_tokens` | Histogram | usd | `service`, `model` | Output token cost |
| `rag.cost.retrieval` | Histogram | usd | `service` | Retrieval cost |
| `rag.cost.evaluation` | Histogram | usd | `service` | Evaluation cost |
| `rag.cost.cache_savings` | Counter | usd | `service` | Cost saved by cache hits |

### Resource Metrics

| Metric Name | Type | Unit | Labels | Description |
|-------------|------|------|--------|-------------|
| `rag.tokens.input` | Histogram | tokens | `service`, `model` | Input token counts |
| `rag.tokens.output` | Histogram | tokens | `service`, `model` | Output token counts |
| `rag.tokens.context` | Histogram | tokens | `service` | Context token counts |
| `rag.retrieval.chunks` | Histogram | count | `service` | Chunks retrieved per request |
| `rag.tools.invocations` | Histogram | count | `service`, `tool` | Tool calls per request |
| `rag.agent.steps` | Histogram | count | `service` | Agent steps per request |

### Safety Metrics

| Metric Name | Type | Unit | Labels | Description |
|-------------|------|------|--------|-------------|
| `rag.safety.injection_detected` | Counter | count | `injection_type`, `service` | Injection attempts detected |
| `rag.safety.pii_detected` | Counter | count | `pii_type`, `service` | PII instances detected |
| `rag.safety.pii_redacted` | Counter | count | `pii_type`, `service` | PII instances redacted |
| `rag.safety.content_policy_hit` | Counter | count | `category`, `service` | Content policy triggers |

### Infrastructure Metrics

| Metric Name | Type | Unit | Labels | Description |
|-------------|------|------|--------|-------------|
| `rag.vector_store.latency` | Histogram | ms | `store`, `operation` | Vector store operation latency |
| `rag.vector_store.errors` | Counter | count | `store`, `error_type` | Vector store errors |
| `rag.llm_provider.latency` | Histogram | ms | `provider`, `model` | LLM API latency |
| `rag.llm_provider.errors` | Counter | count | `provider`, `error_type` | LLM API errors |
| `rag.llm_provider.rate_limited` | Counter | count | `provider` | Rate limit hits |
| `rag.queue.depth` | Gauge | count | `service` | Request queue depth |
| `rag.circuit_breaker.state` | Gauge | state | `dependency` | Circuit breaker state (0=closed, 1=open) |

---

## 3. Events

### Required Events

| Event Name | Severity | Trigger | Required Fields |
|------------|----------|---------|-----------------|
| `ai.request.received` | INFO | Every request | `request_id`, `query_hash`, `service` |
| `ai.request.completed` | INFO | Every completion | `request_id`, `status`, `latency_ms`, `cost_usd` |
| `ai.request.error` | ERROR | Any error | `request_id`, `error_type`, `error_message`, `stack_trace` |
| `ai.request.timeout` | WARN | Request timeout | `request_id`, `timeout_ms`, `partial_result` |
| `ai.safety.injection_detected` | WARN | Injection attempt | `request_id`, `injection_type`, `confidence` |
| `ai.safety.pii_detected` | WARN | PII found | `request_id`, `pii_types`, `action_taken` |
| `ai.safety.blocked` | WARN | Safety block | `request_id`, `block_reason`, `category` |
| `ai.safety.system_prompt_disclosure` | CRITICAL | Prompt extraction attempt | `request_id`, `method` |
| `ai.quality.faithfulness_below_threshold` | WARN | Low faithfulness | `request_id`, `score`, `threshold` |
| `ai.quality.gate_failed` | ERROR | Quality gate failure | `request_id`, `gate_name`, `score`, `threshold` |
| `ai.cost.budget_warning` | WARN | Approaching budget | `service`, `current_spend`, `budget`, `pct` |
| `ai.cost.budget_exceeded` | ERROR | Budget exceeded | `service`, `current_spend`, `budget` |
| `ai.retrieval.no_results` | WARN | Empty retrieval | `request_id`, `query_hash` |
| `ai.retrieval.low_confidence` | WARN | Low retrieval scores | `request_id`, `top_score`, `avg_score` |
| `ai.tool.invocation` | INFO | Tool called | `request_id`, `tool_name`, `tool_status`, `latency_ms` |
| `ai.tool.error` | ERROR | Tool failure | `request_id`, `tool_name`, `error_type` |
| `ai.tool.unauthorized` | WARN | Unauthorized tool access | `request_id`, `tool_name`, `reason` |
| `ai.agent.max_steps_reached` | WARN | Agent step limit | `request_id`, `steps_taken`, `max_steps` |
| `ai.agent.escalation` | INFO | Human escalation | `request_id`, `reason`, `escalation_target` |
| `ai.deployment.started` | INFO | New version deployed | `service`, `version`, `deployment_type` |
| `ai.deployment.rollback` | WARN | Rollback triggered | `service`, `from_version`, `to_version`, `reason` |
| `ai.config.changed` | INFO | Configuration change | `service`, `config_key`, `old_value`, `new_value`, `changed_by` |

---

## 4. Required Dashboards

### Operational Dashboard (Real-Time)

| Panel | Metrics | Alert Threshold |
|-------|---------|-----------------|
| Request Rate | `rag.requests.total` (rate) | > 2x baseline |
| Error Rate | `rag.requests.error / rag.requests.total` | > 1% |
| Latency p95 | `rag.latency.total` (p95) | > 5000ms |
| Faithfulness Trend | `rag.faithfulness.score` (avg, 1hr window) | < 0.90 |
| Cost per Query | `rag.cost.total` (avg) | > $0.05 |
| Safety Blocks | `rag.safety.blocked` (count) | Any increase |
| Cache Hit Rate | `rag.requests.cache_hit / rag.requests.total` | < 20% |
| UNKNOWN Rate | `rag.requests.unknown / rag.requests.total` | > 15% |

### Quality Dashboard (Daily Review)

| Panel | Metrics | Review Frequency |
|-------|---------|-----------------|
| Faithfulness Distribution | `rag.faithfulness.score` histogram | Daily |
| Correctness by Category | `rag.correctness.score` by tags | Weekly |
| Regression Test Results | Golden set pass rate | Per deployment |
| User Feedback Trend | `rag.user.rating` over time | Daily |
| Top Failure Patterns | Grouped error analysis | Weekly |

### Cost Dashboard (Weekly Review)

| Panel | Metrics | Review Frequency |
|-------|---------|-----------------|
| Total Spend | `rag.cost.total` (sum) | Daily |
| Cost by Model | `rag.cost.total` by model | Weekly |
| Cost by Endpoint | `rag.cost.total` by service | Weekly |
| Token Usage | `rag.tokens.input`, `rag.tokens.output` | Daily |
| Cache Savings | `rag.cost.cache_savings` (sum) | Weekly |
| Budget Utilization | Current vs. allocated | Daily |

---

## 5. Alert Rules

### Critical Alerts (Page immediately)

| Alert | Condition | Action |
|-------|-----------|--------|
| Error rate spike | > 5% for 5 minutes | Page on-call engineer |
| Safety breach | Any `system_prompt_disclosure` event | Page security + on-call |
| Budget exceeded | 100% of monthly budget | Notify finance + engineering |
| Service down | Health check fails for 2 minutes | Page on-call engineer |
| PII leakage | Any `pii_detected` in output with `action_taken != 'redacted'` | Page security + on-call |

### Warning Alerts (Notify team channel)

| Alert | Condition | Action |
|-------|-----------|--------|
| Latency degradation | p95 > 5s for 10 minutes | Notify engineering |
| Faithfulness drop | Average < 0.90 for 1 hour | Notify platform team |
| Retrieval quality drop | Average top score < 0.70 for 30 min | Notify platform team |
| Injection attempts | > 3 detected in 1 hour | Notify security |
| UNKNOWN spike | > 20% for 30 minutes | Notify platform + domain team |
| Cost anomaly | > 1.5x daily average by noon | Notify engineering |

### Info Alerts (Log for review)

| Alert | Condition | Action |
|-------|-----------|--------|
| Model version change | Any change detected | Log for audit |
| Config change | Any config change | Log for audit |
| New tool invocation | First use of any tool | Log for review |
| Cache hit rate drop | < 20% for 1 hour | Log for review |

---

## Implementation Reference

### OpenTelemetry Setup (Python)

```python
from opentelemetry import trace, metrics
from opentelemetry.sdk.trace import TracerProvider
from opentelemetry.sdk.trace.export import BatchSpanProcessor
from opentelemetry.sdk.metrics import MeterProvider
from opentelemetry.sdk.metrics.export import PeriodicExportingMetricReader
from opentelemetry.sdk.resources import Resource

resource = Resource.create({
    "service.name": "my-rag-service",
    "service.version": "1.0.0",
    "deployment.environment": "production",
})

# Traces
trace.set_tracer_provider(TracerProvider(resource=resource))
# Add your exporter: OTLP, Jaeger, Datadog, etc.

# Metrics  
reader = PeriodicExportingMetricReader(exporter)
metrics.set_meter_provider(MeterProvider(resource=resource, metric_readers=[reader]))

# Usage
tracer = trace.get_tracer("rag-service")
meter = metrics.get_meter("rag-service")

with tracer.start_as_current_span("rag.query") as span:
    span.set_attribute("request.id", request_id)
    span.set_attribute("model.id", model_id)
    # ... your logic ...
```
