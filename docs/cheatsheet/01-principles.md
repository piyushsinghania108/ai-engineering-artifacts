# Section 1: Principles & Decisions

> Sections 1–4 of the Elite AI Engineering Cheatsheet

[← Back to Table of Contents](README.md) · [Next: LLM & Inference →](02-llm-inference.md)

---

## 1. AI Stack Taxonomy

| Term | Definition | What It Is Not |
|------|------------|----------------|
| **AI** | Broad field of systems performing intelligent tasks | Not limited to one model family |
| **ML** | Learning patterns from data instead of fixed rules | Not only neural networks |
| **DL** | ML using deep neural networks for hierarchical representations | Not all of ML |
| **GenAI** | Systems generating new content (text, code, images, audio, video) | Not only chatbots |
| **LLMs** | Large language models trained for next-token prediction and generation | Not a complete product architecture |
| **RAG** | Architecture that grounds generation in retrieved external knowledge | Not a model type |
| **Agentic AI** | Bounded systems that plan, use tools, maintain state, and act toward goals | Not unrestricted autonomy |

**Practical Evolution Path:**

```
Prompt + tools → RAG for grounding → Fine-tuning for behavior → Agents only when multi-step orchestration is required.
```

---

## 2. Architecture Decision Record

| Situation | Default Choice | Rule / Threshold |
|-----------|---------------|------------------|
| Facts change frequently or citations needed | **RAG** | Use when grounding > pure style |
| Need consistent tone, format, or tool behavior | **Fine-tune** (LoRA/QLoRA) | Only after prompt + RAG baseline fails |
| Multi-step tool use, branching, or state | **Agent** (LangGraph) | Only if >2 sequential external actions |
| Simple single-step task | **Prompt + Tool Calling** | Default for ~80% of internal tools |
| High-risk or regulated use case | **Governed Workflow** | Mandatory human review + full audit logs |

---

## 3. Foundations and Mindset

### Core Principle

> **Data quality beats model sophistication. Model choice beats prompt polishing. Evaluation governs everything.**

### Skills Prioritization

| Area | Must-Have for Production | Why |
|------|--------------------------|-----|
| **Math** | Linear algebra, probability, optimization, calibration scoring | Error analysis and confidence |
| **Python** | Typing, async, testing, profiling, packaging | Maintainable services |
| **Systems** | Docker, K8s, CI/CD, queues, caching | AI is a distributed system |
| **Data** | Validation, lineage, versioning, schema contracts | Root cause of most silent failures |
| **Observability** | Traces, metrics, cost tracking, events | Required for SLA ownership |

### Key Anti-Patterns

- ⛔ Over-focusing on prompts before fixing data quality.
- ⛔ Building agents before defining success criteria.
- ⛔ Shipping without golden sets and observability.

---

## 4. Classical ML and Deep Learning

### Default Decision Tree

```
Tabular     → LightGBM / XGBoost first.
Small data  → Classical + feature engineering.
Images/Video → Vision Transformers / CNNs.
Text        → LLM + RAG.
```

### Production Pipeline

1. Define KPI + negative cases.
2. Data validation + schema contracts.
3. Proper splits.
4. Experiment tracking.
5. Evaluate (metric + calibration + fairness).
6. Package with rollback plan.

### Quality Gates

- Beats naive baseline.
- No unexplained subgroup gaps.
