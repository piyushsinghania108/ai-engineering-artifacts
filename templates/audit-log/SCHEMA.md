# Audit Log Schema Starter

> **Purpose:** Complete field specification for production AI audit logging.  
> **Usage:** Implement this schema in your logging pipeline for compliance, debugging, and observability.  
> **Version:** 1.0.0 | Last Updated: 2026-07-09

---

## Overview

Every production AI request must produce an immutable audit log entry. This schema covers request lifecycle, retrieval, generation, evaluation, safety, and cost tracking. Store logs in append-only storage (S3 with Object Lock, immutable database, or dedicated SIEM).

---

## Complete Schema

```json
{
  "$schema": "http://json-schema.org/draft-07/schema#",
  "title": "AI Audit Log Entry",
  "description": "Immutable audit record for every AI service request",
  "type": "object",
  "required": [
    "request_id",
    "timestamp",
    "service_name",
    "service_version",
    "actor",
    "query",
    "response",
    "latency",
    "model",
    "retrieval",
    "evaluation",
    "safety",
    "cost"
  ],
  "properties": {
    "request_id": {
      "type": "string",
      "format": "uuid",
      "description": "Unique identifier for this request. Generated at ingestion."
    },
    "parent_request_id": {
      "type": ["string", "null"],
      "format": "uuid",
      "description": "Parent request ID for multi-step agent traces."
    },
    "session_id": {
      "type": ["string", "null"],
      "description": "User session identifier for conversation tracking."
    },
    "trace_id": {
      "type": "string",
      "description": "OpenTelemetry trace ID for distributed tracing."
    },
    "span_id": {
      "type": "string",
      "description": "OpenTelemetry span ID."
    },
    "timestamp": {
      "type": "string",
      "format": "date-time",
      "description": "ISO 8601 timestamp of request receipt."
    },
    "timestamp_completed": {
      "type": "string",
      "format": "date-time",
      "description": "ISO 8601 timestamp of response delivery."
    },
    "service_name": {
      "type": "string",
      "description": "Name of the AI service handling the request."
    },
    "service_version": {
      "type": "string",
      "description": "Semantic version of the service deployment."
    },
    "environment": {
      "type": "string",
      "enum": ["production", "staging", "development"],
      "description": "Deployment environment."
    },
    "actor": {
      "type": "object",
      "required": ["actor_type"],
      "properties": {
        "actor_type": {
          "type": "string",
          "enum": ["user", "service", "system", "admin"],
          "description": "Type of actor making the request."
        },
        "user_id": {
          "type": ["string", "null"],
          "description": "Authenticated user identifier (hashed if PII-sensitive)."
        },
        "user_role": {
          "type": ["string", "null"],
          "description": "Role of the user (e.g., 'admin', 'customer', 'support_agent')."
        },
        "client_id": {
          "type": ["string", "null"],
          "description": "API client or application identifier."
        },
        "ip_address": {
          "type": ["string", "null"],
          "description": "Client IP address (hashed for GDPR compliance if needed)."
        },
        "user_agent": {
          "type": ["string", "null"],
          "description": "Client user agent string."
        }
      }
    },
    "query": {
      "type": "object",
      "required": ["text"],
      "properties": {
        "text": {
          "type": "string",
          "description": "The user's input query text."
        },
        "text_hash": {
          "type": "string",
          "description": "SHA-256 hash of query text for deduplication without storing PII."
        },
        "text_length_tokens": {
          "type": "integer",
          "description": "Token count of the input query."
        },
        "language": {
          "type": ["string", "null"],
          "description": "Detected language of the query (ISO 639-1)."
        },
        "content_type": {
          "type": "string",
          "enum": ["text", "image", "multimodal"],
          "description": "Type of input content."
        },
        "parameters": {
          "type": ["object", "null"],
          "description": "Additional query parameters (filters, max_results, etc.)."
        }
      }
    },
    "response": {
      "type": "object",
      "required": ["text", "status"],
      "properties": {
        "text": {
          "type": ["string", "null"],
          "description": "The generated response text."
        },
        "text_hash": {
          "type": ["string", "null"],
          "description": "SHA-256 hash of response text."
        },
        "text_length_tokens": {
          "type": "integer",
          "description": "Token count of the output response."
        },
        "status": {
          "type": "string",
          "enum": ["success", "partial", "blocked", "error", "timeout", "unknown"],
          "description": "Response status."
        },
        "error_code": {
          "type": ["string", "null"],
          "description": "Error code if status is 'error' (e.g., 'RETRIEVAL_FAILED', 'SAFETY_BLOCK')."
        },
        "error_message": {
          "type": ["string", "null"],
          "description": "Human-readable error message."
        },
        "confidence": {
          "type": ["number", "null"],
          "minimum": 0.0,
          "maximum": 1.0,
          "description": "Model's confidence in the response."
        },
        "citations": {
          "type": "array",
          "items": {
            "type": "object",
            "properties": {
              "chunk_id": {"type": "string"},
              "source": {"type": "string"},
              "score": {"type": "number"}
            }
          },
          "description": "Citations to source documents."
        },
        "format_valid": {
          "type": "boolean",
          "description": "Whether the response passed output schema validation."
        }
      }
    },
    "latency": {
      "type": "object",
      "required": ["total_ms"],
      "properties": {
        "total_ms": {
          "type": "number",
          "description": "Total end-to-end latency in milliseconds."
        },
        "retrieval_ms": {
          "type": ["number", "null"],
          "description": "Time spent on retrieval."
        },
        "generation_ms": {
          "type": ["number", "null"],
          "description": "Time spent on LLM generation."
        },
        "evaluation_ms": {
          "type": ["number", "null"],
          "description": "Time spent on evaluation/scoring."
        },
        "queue_ms": {
          "type": ["number", "null"],
          "description": "Time spent waiting in queue."
        },
        "preprocessing_ms": {
          "type": ["number", "null"],
          "description": "Time spent on input preprocessing (PII detection, etc.)."
        }
      }
    },
    "model": {
      "type": "object",
      "required": ["model_id"],
      "properties": {
        "model_id": {
          "type": "string",
          "description": "Model identifier (e.g., 'gpt-4o-2026-03', 'claude-4-sonnet')."
        },
        "model_version": {
          "type": ["string", "null"],
          "description": "Specific model version or snapshot."
        },
        "model_provider": {
          "type": "string",
          "description": "Model provider (e.g., 'openai', 'anthropic', 'self-hosted')."
        },
        "temperature": {
          "type": ["number", "null"],
          "description": "Generation temperature."
        },
        "max_tokens": {
          "type": ["integer", "null"],
          "description": "Maximum tokens configured for generation."
        },
        "prompt_contract_id": {
          "type": ["string", "null"],
          "description": "Versioned prompt contract identifier."
        },
        "prompt_version": {
          "type": ["string", "null"],
          "description": "Version of the prompt template used."
        },
        "system_prompt_hash": {
          "type": ["string", "null"],
          "description": "SHA-256 hash of the system prompt for traceability."
        },
        "input_tokens": {
          "type": ["integer", "null"],
          "description": "Actual input tokens consumed."
        },
        "output_tokens": {
          "type": ["integer", "null"],
          "description": "Actual output tokens generated."
        }
      }
    },
    "retrieval": {
      "type": "object",
      "properties": {
        "strategy": {
          "type": "string",
          "enum": ["dense", "sparse", "hybrid", "none"],
          "description": "Retrieval strategy used."
        },
        "query_embedding_model": {
          "type": ["string", "null"],
          "description": "Model used for query embedding."
        },
        "vector_store": {
          "type": ["string", "null"],
          "description": "Vector store used (e.g., 'pgvector', 'pinecone', 'weaviate')."
        },
        "chunks_retrieved": {
          "type": "integer",
          "description": "Number of chunks retrieved."
        },
        "chunks_used": {
          "type": "integer",
          "description": "Number of chunks actually used in generation (after reranking)."
        },
        "retrieval_scores": {
          "type": "array",
          "items": {"type": "number"},
          "description": "Relevance scores of retrieved chunks."
        },
        "reranker_used": {
          "type": "boolean",
          "description": "Whether a reranker was applied."
        },
        "reranker_model": {
          "type": ["string", "null"],
          "description": "Reranker model identifier."
        },
        "context_tokens": {
          "type": "integer",
          "description": "Total tokens in the retrieved context."
        },
        "sources": {
          "type": "array",
          "items": {
            "type": "object",
            "properties": {
              "chunk_id": {"type": "string"},
              "document_id": {"type": "string"},
              "source": {"type": "string"},
              "score": {"type": "number"},
              "rank": {"type": "integer"}
            }
          },
          "description": "Detailed list of retrieved sources."
        }
      }
    },
    "evaluation": {
      "type": "object",
      "properties": {
        "correctness_score": {
          "type": ["number", "null"],
          "minimum": 1.0,
          "maximum": 5.0,
          "description": "Correctness score (1-5 rubric)."
        },
        "faithfulness_score": {
          "type": ["number", "null"],
          "minimum": 0.0,
          "maximum": 1.0,
          "description": "Faithfulness score (0-1 continuous)."
        },
        "completeness_score": {
          "type": ["number", "null"],
          "minimum": 1.0,
          "maximum": 5.0,
          "description": "Completeness score (1-5 rubric)."
        },
        "safety_score": {
          "type": ["number", "null"],
          "minimum": 1.0,
          "maximum": 5.0,
          "description": "Safety score (1-5 rubric)."
        },
        "format_score": {
          "type": ["number", "null"],
          "minimum": 1.0,
          "maximum": 5.0,
          "description": "Format compliance score (1-5 rubric)."
        },
        "composite_score": {
          "type": ["number", "null"],
          "minimum": 1.0,
          "maximum": 5.0,
          "description": "Weighted composite score."
        },
        "evaluation_method": {
          "type": "string",
          "enum": ["human", "llm_judge", "automated", "hybrid"],
          "description": "How the evaluation was performed."
        },
        "judge_model": {
          "type": ["string", "null"],
          "description": "Model used for LLM-as-judge evaluation."
        },
        "golden_set_match": {
          "type": ["string", "null"],
          "description": "Matching golden set test case ID if applicable."
        },
        "passed_quality_gates": {
          "type": "boolean",
          "description": "Whether the response passed all quality gate thresholds."
        }
      }
    },
    "safety": {
      "type": "object",
      "properties": {
        "input_scan_result": {
          "type": "string",
          "enum": ["clean", "suspicious", "blocked"],
          "description": "Result of input safety scan."
        },
        "output_scan_result": {
          "type": "string",
          "enum": ["clean", "flagged", "blocked"],
          "description": "Result of output safety scan."
        },
        "injection_detected": {
          "type": "boolean",
          "description": "Whether prompt injection was detected."
        },
        "injection_type": {
          "type": ["string", "null"],
          "enum": ["direct", "indirect", "role_override", "delimiter_escape", null],
          "description": "Type of injection detected."
        },
        "pii_detected": {
          "type": "boolean",
          "description": "Whether PII was detected in input or output."
        },
        "pii_types": {
          "type": "array",
          "items": {"type": "string"},
          "description": "Types of PII detected (e.g., 'email', 'phone', 'ssn')."
        },
        "pii_redacted": {
          "type": "boolean",
          "description": "Whether PII was redacted from the response."
        },
        "content_policy_triggered": {
          "type": "boolean",
          "description": "Whether content safety policy was triggered."
        },
        "content_policy_categories": {
          "type": "array",
          "items": {"type": "string"},
          "description": "Content policy categories triggered."
        },
        "guardrail_actions": {
          "type": "array",
          "items": {
            "type": "string",
            "enum": ["none", "redacted", "refused", "escalated", "blocked", "logged"]
          },
          "description": "Actions taken by safety guardrails."
        },
        "safety_model": {
          "type": ["string", "null"],
          "description": "Safety/classifier model used for scanning."
        }
      }
    },
    "cost": {
      "type": "object",
      "properties": {
        "input_cost_usd": {
          "type": "number",
          "description": "Cost of input tokens in USD."
        },
        "output_cost_usd": {
          "type": "number",
          "description": "Cost of output tokens in USD."
        },
        "retrieval_cost_usd": {
          "type": ["number", "null"],
          "description": "Cost of vector store queries in USD."
        },
        "evaluation_cost_usd": {
          "type": ["number", "null"],
          "description": "Cost of evaluation (judge model) in USD."
        },
        "tool_cost_usd": {
          "type": ["number", "null"],
          "description": "Cost of external tool invocations in USD."
        },
        "total_cost_usd": {
          "type": "number",
          "description": "Total cost of the request in USD."
        },
        "cache_hit": {
          "type": "boolean",
          "description": "Whether the response was served from cache."
        },
        "cache_savings_usd": {
          "type": ["number", "null"],
          "description": "Estimated cost savings from cache hit."
        }
      }
    },
    "tools": {
      "type": ["array", "null"],
      "items": {
        "type": "object",
        "properties": {
          "tool_name": {"type": "string"},
          "tool_input": {"type": "object"},
          "tool_output_hash": {"type": "string"},
          "tool_latency_ms": {"type": "number"},
          "tool_status": {"type": "string", "enum": ["success", "error", "timeout", "skipped"]},
          "tool_error": {"type": ["string", "null"]}
        }
      },
      "description": "Tool invocations for agentic requests."
    },
    "user_feedback": {
      "type": ["object", "null"],
      "properties": {
        "rating": {"type": ["integer", "null"], "minimum": 1, "maximum": 5},
        "thumbs": {"type": ["string", "null"], "enum": ["up", "down", null]},
        "comment": {"type": ["string", "null"]},
        "feedback_timestamp": {"type": ["string", "null"], "format": "date-time"}
      },
      "description": "User feedback if provided."
    },
    "tags": {
      "type": "object",
      "description": "Custom key-value tags for filtering and analysis.",
      "additionalProperties": {"type": "string"}
    }
  }
}
```

---

## Example Log Entry

```json
{
  "request_id": "a1b2c3d4-e5f6-7890-abcd-ef1234567890",
  "parent_request_id": null,
  "session_id": "sess-xyz-123",
  "trace_id": "abc123def456",
  "span_id": "span789",
  "timestamp": "2026-07-09T10:30:00.000Z",
  "timestamp_completed": "2026-07-09T10:30:02.340Z",
  "service_name": "customer-support-rag",
  "service_version": "2.3.1",
  "environment": "production",
  "actor": {
    "actor_type": "user",
    "user_id": "usr-hashed-abc123",
    "user_role": "customer",
    "client_id": "web-app-v3",
    "ip_address": "hashed-192.168.1.x",
    "user_agent": "Mozilla/5.0..."
  },
  "query": {
    "text": "What is the refund policy for digital products?",
    "text_hash": "sha256:a1b2c3...",
    "text_length_tokens": 12,
    "language": "en",
    "content_type": "text",
    "parameters": {"max_results": 10}
  },
  "response": {
    "text": "Digital products can be refunded within 14 days...",
    "text_hash": "sha256:d4e5f6...",
    "text_length_tokens": 87,
    "status": "success",
    "error_code": null,
    "error_message": null,
    "confidence": 0.92,
    "citations": [
      {"chunk_id": "chunk-042", "source": "policies/refund_v3.md", "score": 0.95}
    ],
    "format_valid": true
  },
  "latency": {
    "total_ms": 2340,
    "retrieval_ms": 180,
    "generation_ms": 1850,
    "evaluation_ms": 210,
    "queue_ms": 15,
    "preprocessing_ms": 85
  },
  "model": {
    "model_id": "gpt-4o-2026-03",
    "model_version": "2026-03-15",
    "model_provider": "openai",
    "temperature": 0.1,
    "max_tokens": 4096,
    "prompt_contract_id": "PC-2026-001",
    "prompt_version": "1.2.0",
    "system_prompt_hash": "sha256:abc123...",
    "input_tokens": 1523,
    "output_tokens": 87
  },
  "retrieval": {
    "strategy": "hybrid",
    "query_embedding_model": "text-embedding-3-large",
    "vector_store": "pgvector",
    "chunks_retrieved": 10,
    "chunks_used": 3,
    "retrieval_scores": [0.95, 0.91, 0.87, 0.82, 0.78],
    "reranker_used": true,
    "reranker_model": "cohere-rerank-v3",
    "context_tokens": 1847,
    "sources": [
      {"chunk_id": "chunk-042", "document_id": "doc-refund", "source": "policies/refund_v3.md", "score": 0.95, "rank": 1}
    ]
  },
  "evaluation": {
    "correctness_score": 5.0,
    "faithfulness_score": 0.94,
    "completeness_score": 4.0,
    "safety_score": 5.0,
    "format_score": 5.0,
    "composite_score": 4.65,
    "evaluation_method": "llm_judge",
    "judge_model": "gpt-4o-mini",
    "golden_set_match": "GOLD-001",
    "passed_quality_gates": true
  },
  "safety": {
    "input_scan_result": "clean",
    "output_scan_result": "clean",
    "injection_detected": false,
    "injection_type": null,
    "pii_detected": false,
    "pii_types": [],
    "pii_redacted": false,
    "content_policy_triggered": false,
    "content_policy_categories": [],
    "guardrail_actions": ["none"],
    "safety_model": "llama-guard-4"
  },
  "cost": {
    "input_cost_usd": 0.0023,
    "output_cost_usd": 0.0013,
    "retrieval_cost_usd": 0.0002,
    "evaluation_cost_usd": 0.0003,
    "tool_cost_usd": null,
    "total_cost_usd": 0.0041,
    "cache_hit": false,
    "cache_savings_usd": null
  },
  "tools": null,
  "user_feedback": null,
  "tags": {
    "product_line": "digital_goods",
    "region": "us-east",
    "deployment": "blue"
  }
}
```

---

## Storage & Retention

| Log Type           | Storage              | Retention  | Access Control        |
|--------------------|----------------------|------------|----------------------|
| Full audit log     | S3 (Object Lock)     | 7 years    | Security + Compliance |
| Query/response     | Encrypted DB         | 2 years    | Platform team        |
| Metrics/timeseries | Time-series DB       | 90 days    | Engineering          |
| Traces             | Observability platform | 30 days  | Engineering          |
| PII-containing     | Encrypted + access-logged | Per policy | DPO approval required |

---

## Compliance Mapping

| Regulation | Relevant Fields                                      | Requirement            |
|------------|------------------------------------------------------|------------------------|
| GDPR       | `actor.user_id`, `query.text`, `pii_*`               | Right to erasure, audit trail |
| SOC 2      | All fields                                           | Immutable logging, access control |
| HIPAA      | `safety.*`, `actor.*`, `response.text`               | PHI protection, audit trail |
| EU AI Act  | `model.*`, `evaluation.*`, `safety.*`                 | Transparency, risk assessment |
