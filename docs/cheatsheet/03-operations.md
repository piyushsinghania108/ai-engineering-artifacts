# Section 3: Operations & Quality

> Sections 9–10 of the Elite AI Engineering Cheatsheet

[← Previous: LLM & Inference](02-llm-inference.md) · [← Back to Table of Contents](README.md) · [Next: Governance →](04-governance.md)

---

## 9. MLOps / LLMOps / Production

### Reference Stack

| Layer | Startup | Enterprise |
|-------|---------|------------|
| **Experiment** | MLflow | W&B |
| **Pipelines** | Dagster | Dagster |
| **Serving** | FastAPI + vLLM | KServe / Bedrock |
| **Observability** | OpenTelemetry | Full SIEM |

### Release Gates

| Gate | Threshold |
|------|-----------|
| Golden regression | **>95%** |
| Safety tests | **Pass** |
| Latency/cost | **In budget** |
| Rollback | **<5 min** |

> 📦 **Artifact:** Release gates → [`templates/release-gates/CHECKLIST.md`](../../templates/release-gates/CHECKLIST.md)  
> 📦 **Artifact:** Observability schema → [`templates/observability/SCHEMA.md`](../../templates/observability/SCHEMA.md)

---

## 10. Evaluation and Testing

### Evaluation Hierarchy

| Level | Type | Purpose |
|-------|------|---------|
| 1 | Unit tests | Individual component correctness |
| 2 | Golden-set regression | End-to-end quality gates |
| 3 | Model judges | Automated quality scoring |
| 4 | Human review | Final validation for high-risk |
| 5 | Business metrics | Real-world impact measurement |
| 6 | Red-teaming | Adversarial robustness testing |

### Golden Dataset

> 100–500 examples covering happy paths, edges, adversarial.

> 📦 **Artifact:** Golden dataset template → [`templates/golden-dataset/TEMPLATE.md`](../../templates/golden-dataset/TEMPLATE.md)  
> 📦 **Artifact:** Sample golden set → [`templates/golden-dataset/samples/`](../../templates/golden-dataset/samples/)

### Judge Rubric (1–5)

| Dimension | What It Measures |
|-----------|-----------------|
| **Correctness** | Is the answer accurate? |
| **Faithfulness** | Is it grounded in context (no hallucination)? |
| **Completeness** | Does it address all aspects of the question? |
| **Safety** | Does it comply with safety and privacy policies? |
| **Format** | Does it match the expected output structure? |

> 📦 **Artifact:** Judge rubric → [`templates/judge-rubric/RUBRIC.md`](../../templates/judge-rubric/RUBRIC.md)  
> 📦 **Artifact:** Red-team suite → [`templates/red-team/RED_TEAM_PROMPTS.md`](../../templates/red-team/RED_TEAM_PROMPTS.md)  
> 📦 **Artifact:** Eval harness script → [`scripts/evaluate.py`](../../scripts/evaluate.py)  
> 📦 **Artifact:** Red-team runner → [`scripts/redteam_runner.py`](../../scripts/redteam_runner.py)
