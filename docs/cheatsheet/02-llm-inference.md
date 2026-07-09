# Section 2: LLM, RAG, Fine-Tuning & Agents

> Sections 5–8 of the Elite AI Engineering Cheatsheet

[← Previous: Principles](01-principles.md) · [← Back to Table of Contents](README.md) · [Next: Operations →](03-operations.md)

---

## 5. LLMs and Inference

### Model Routing Table (2026)

| Need | Recommended Class | Tier | Best Use |
|------|-------------------|------|----------|
| High-stakes reasoning | o-series / Claude 4 | High | Complex tasks |
| Fast chat / extraction | Claude 3.5 / Llama 4 | Medium | General |
| Private / on-prem | Llama 4 / Mistral / Qwen | Low | Regulated |
| Long context | Long-context variants | Medium-High | After RAG |

### Inference Defaults

| Setting | Default |
|---------|---------|
| Serving | **vLLM** |
| Optimization | 4/8-bit quantization + continuous batching |
| Safety | Structured outputs + schema validation |

---

## 6. RAG and Knowledge Systems

### Pipeline Defaults

| Component | Default |
|-----------|---------|
| Chunk size | 512–1024 tokens, 20% overlap |
| Retrieval | Hybrid + reranker |
| Generation | Strict grounding + "UNKNOWN" + citations |

### Vector Store Comparison

| Store | Best For | Pros | Cons |
|-------|----------|------|------|
| **PGVector** | Cost-sensitive | Cheap, integrated | Scaling |
| **Pinecone** | Managed scale | Excellent UX | Cost |
| **Weaviate** | Rich metadata | Flexible | Complexity |

### Quality Gates

| Gate | Threshold |
|------|-----------|
| Context recall | **> 85%** |
| Faithfulness | **> 90%** |

> 📦 **Artifact:** Full RAG pipeline config → [`config/rag-pipeline.yaml`](../../config/rag-pipeline.yaml)

---

## 7. Fine-Tuning and Adaptation

### Rule

> Fine-tune only after prompt + RAG baselines fail on patterned issues.

### Defaults

| Setting | Default |
|---------|---------|
| Method | **QLoRA** (rank 16–32) |
| Data | 1k–10k high-quality examples |
| Tools | Unsloth / Axolotl |

---

## 8. Agents and Orchestration

### Rule

> Use only when >2 sequential tool calls or state is required.

### Production Loop

```
Perceive → Short Plan → Act (one tool) → Observe → Update → Check → Finish/Loop
```

### Defaults

| Setting | Default |
|---------|---------|
| Framework | **LangGraph** |
| Constraints | Max steps, max cost, sandbox, escalation |

> 📦 **Artifact:** LangGraph agent skeleton → [`examples/langgraph-agent/agent.py`](../../examples/langgraph-agent/agent.py)
