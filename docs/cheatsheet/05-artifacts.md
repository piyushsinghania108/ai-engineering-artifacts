# Section 5: Artifacts & Quick Reference

> Section 14 of the Elite AI Engineering Cheatsheet — All artifact links and use-case lookup

[← Previous: Governance](04-governance.md) · [← Back to Table of Contents](README.md)

---

## 14. Reusable Templates (Artifacts)

All artifacts are available as individual, production-grade files.

### Templates (13 Core Artifacts)

| # | Artifact | Description | Link |
|---|----------|-------------|------|
| 01 | **Prompt Contract** | Formal system/dev/user prompt with grounding rules, output schema, failure policy, quality gates | [Open →](../../templates/prompt-contract/TEMPLATE.md) |
| 02 | **Red-Team Prompts** | 22 adversarial prompts across 7 categories: injection, authority escalation, tool abuse, loop exhaustion, grounding bypass, PII exfiltration, safety bypass | [Open →](../../templates/red-team/RED_TEAM_PROMPTS.md) |
| 03 | **Incident Postmortem** | Root cause categories, detection gap analysis, blast radius, rollback details, regression test generation, control changes | [Open →](../../templates/postmortem/TEMPLATE.md) |
| 04 | **Golden Dataset** | JSONL schema, tag taxonomy, size guidelines, 17 sample examples | [Open →](../../templates/golden-dataset/TEMPLATE.md) |
| 05 | **Judge Rubric** | 1-5 scoring for Correctness, Faithfulness, Completeness, Safety, Format | [Open →](../../templates/judge-rubric/RUBRIC.md) |
| 06 | **Audit Log** | 60+ field JSON schema for request traceability | [Open →](../../templates/audit-log/SCHEMA.md) |
| 07 | **Retention Matrix** | Risk-calibrated logging, retention, access controls, review cadences | [Open →](../../templates/retention-matrix/MATRIX.md) |
| 08 | **Release Gates** | 10 gate categories with measurable pass/fail criteria, CI/CD automation | [Open →](../../templates/release-gates/CHECKLIST.md) |
| 09 | **Observability** | 50+ metrics, 22 events, dashboards, alert rules | [Open →](../../templates/observability/SCHEMA.md) |
| 10 | **Team Model** | RACI for 50+ activities, coordination protocols, escalation matrix | [Open →](../../templates/team-model/RACI.md) |
| 11 | **Failure Playbooks** | 7 playbooks: hallucination, retrieval, tools, latency, injection, outage, poisoning | [Open →](../../templates/failure-playbooks/PLAYBOOKS.md) |

### Configuration (2)

| # | Artifact | Description | Link |
|---|----------|-------------|------|
| 12 | **RAG Pipeline Config** | Complete YAML: retrieval, chunking, model routing, prompts, evaluation, caching, safety, cost | [Open →](../../config/rag-pipeline.yaml) |
| 13 | **Production Skeleton** | Working FastAPI + RAG with retrieval, generation, eval, tracing, caching | [Open →](../../service/main.py) |

### Scripts (3)

| Script | Description | Link |
|--------|-------------|------|
| `evaluate.py` | Golden set evaluation harness with LLM-as-judge | [Open →](../../scripts/evaluate.py) |
| `redteam_runner.py` | 17 built-in adversarial tests with violation detection | [Open →](../../scripts/redteam_runner.py) |
| `cost_tracker.py` | Cost calculator with pricing for 20+ models | [Open →](../../scripts/cost_tracker.py) |

### Supporting Files

| Category | Link |
|----------|------|
| Grafana dashboard, Prometheus alerts, OTEL config | [config/](../../config/) |
| Dockerfile, docker-compose, K8s manifests | [deploy/](../../deploy/) |
| PII redactor, security policy, compliance mapping | [security/](../../security/) |
| LangGraph agent, feature flags | [examples/](../../examples/) |

---

## Quick Reference: Artifact → Use Case

| I need to... | Go here |
|-------------|---------|
| Start a new RAG service | [`service/`](../../service/) + [`config/rag-pipeline.yaml`](../../config/rag-pipeline.yaml) |
| Define a production prompt | [`templates/prompt-contract/`](../../templates/prompt-contract/TEMPLATE.md) |
| Test system robustness | [`templates/red-team/`](../../templates/red-team/RED_TEAM_PROMPTS.md) + [`scripts/redteam_runner.py`](../../scripts/redteam_runner.py) |
| Handle a production incident | [`templates/postmortem/`](../../templates/postmortem/TEMPLATE.md) + [`templates/failure-playbooks/`](../../templates/failure-playbooks/PLAYBOOKS.md) |
| Build an evaluation dataset | [`templates/golden-dataset/`](../../templates/golden-dataset/TEMPLATE.md) |
| Run automated evaluation | [`scripts/evaluate.py`](../../scripts/evaluate.py) |
| Score AI responses consistently | [`templates/judge-rubric/`](../../templates/judge-rubric/RUBRIC.md) |
| Set up production logging | [`templates/audit-log/`](../../templates/audit-log/SCHEMA.md) |
| Define data retention policies | [`templates/retention-matrix/`](../../templates/retention-matrix/MATRIX.md) |
| Create deployment quality gates | [`templates/release-gates/`](../../templates/release-gates/CHECKLIST.md) |
| Set up monitoring and alerts | [`templates/observability/`](../../templates/observability/SCHEMA.md) + [`config/grafana/`](../../config/grafana/) |
| Clarify team responsibilities | [`templates/team-model/`](../../templates/team-model/RACI.md) |
| Recover from a specific failure | [`templates/failure-playbooks/`](../../templates/failure-playbooks/PLAYBOOKS.md) |
| Configure a RAG pipeline | [`config/rag-pipeline.yaml`](../../config/rag-pipeline.yaml) |
| Set up CI/CD | [`.github/workflows/ci-cd.yml`](../../.github/workflows/ci-cd.yml) |
| Deploy to Kubernetes | [`deploy/k8s/`](../../deploy/k8s/deployment.yaml) |
| Track costs across models | [`scripts/cost_tracker.py`](../../scripts/cost_tracker.py) |
| Redact PII from data | [`security/pii_redactor.py`](../../security/pii_redactor.py) |
| Build an agentic service | [`examples/langgraph-agent/`](../../examples/langgraph-agent/agent.py) |
| Manage feature flags | [`config/feature-flags.yaml`](../../config/feature-flags.yaml) |
| Prepare for compliance audit | [`security/COMPLIANCE_MAPPING.md`](../../security/COMPLIANCE_MAPPING.md) |
| Understand the architecture | [`docs/architecture.md`](../architecture.md) |

---

## 15. Final Standard

> This document is a true operating system that enables teams to choose architecture, build, evaluate, monitor, recover, and scale without guesswork. It is ready for internal use and maintenance.
