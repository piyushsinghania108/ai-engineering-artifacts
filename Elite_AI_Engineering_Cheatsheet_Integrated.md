<h1 align="center">Elite AI Engineering Cheatsheet</h1>
<h2 align="center">Zero to Enterprise Production Mastery (100/100 Edition)</h2>

<p align="center">
  <strong>Version:</strong> July 2026 &nbsp;|&nbsp; 
  <strong>Audience:</strong> Staff+ AI Engineers, AI Platform Teams, Applied AI Leads
</p>

<p align="center">
  A compact operating system for building, evaluating, deploying, governing, and scaling reliable AI systems in production.
</p>

---

## How to Use This Document

Use it in three layers:

1. **Principles** — Mindset, constraints, and high-level decision rules.
2. **Defaults** — Opinionated "if X, do Y" recommendations with thresholds.
3. **Artifacts** — Copy-paste templates, schemas, checklists, code skeletons, and playbooks.

---

## Non-Negotiables (2026)

| # | Non-Negotiable |
|---|----------------|
| 1 | Evaluation harness before any production launch. |
| 2 | Retrieval for changing knowledge; fine-tuning for stable behavior; agents only for genuine multi-step tool use with clear boundaries. |
| 3 | Every production system must emit full traces, metrics, cost data, and rollback metadata. |
| 4 | High-risk use cases require governance by design (automatic logging, traceability, human review). |

---

## Table of Contents

### Core Sections

- [1. AI Stack Taxonomy](#1-ai-stack-taxonomy)
- [2. Architecture Decision Record](#2-architecture-decision-record)
- [3. Foundations and Mindset](#3-foundations-and-mindset)
- [4. Classical ML and Deep Learning](#4-classical-ml-and-deep-learning)
- [5. LLMs and Inference](#5-llms-and-inference)
- [6. RAG and Knowledge Systems](#6-rag-and-knowledge-systems)
- [7. Fine-Tuning and Adaptation](#7-fine-tuning-and-adaptation)
- [8. Agents and Orchestration](#8-agents-and-orchestration)
- [9. MLOps / LLMOps / Production](#9-mlops--llmops--production)
- [10. Evaluation and Testing](#10-evaluation-and-testing)
- [11. Failure Playbooks](#11-failure-playbooks)
- [12. Security and Governance](#12-security-and-governance)
- [13. Team Operating Model](#13-team-operating-model)
- [14. Reusable Templates (Artifacts)](#14-reusable-templates-artifacts)
- [15. Final Standard](#15-final-standard)

### Production-Grade Artifacts

| # | Artifact | Type | Link |
|---|----------|------|------|
| 01 | Prompt Contract Template | Template | [Open →](./01-prompt-contract/prompt_contract_template.md) |
| 02 | Red-Team Starter Prompts | Test Suite | [Open →](./02-red-team-prompts/red_team_starter_prompts.md) |
| 03 | Incident Postmortem Template | Template | [Open →](./03-incident-postmortem/incident_postmortem_template.md) |
| 04 | Production Skeleton (FastAPI + RAG) | Code | [Open →](./04-production-skeleton/main.py) |
| 05 | Golden Dataset Template | Guide | [Open →](./05-golden-dataset/golden_dataset_template.md) |
| 06 | Judge Rubric Template | Rubric | [Open →](./06-judge-rubric/judge_rubric_template.md) |
| 07 | Audit Log Schema | Schema | [Open →](./07-audit-log/audit_log_schema.md) |
| 08 | Retention Matrix | Policy | [Open →](./08-retention-matrix/retention_matrix.md) |
| 09 | Release Gates Checklist | Checklist | [Open →](./09-release-gates/release_gates_checklist.md) |
| 10 | Observability Schema | Schema | [Open →](./10-observability/observability_schema.md) |
| 11 | Team Operating Model (RACI) | RACI Matrix | [Open →](./11-team-operating-model/team_operating_model.md) |
| 12 | Failure Playbooks | Playbook | [Open →](./12-failure-playbooks/failure_playbooks.md) |
| 13 | RAG Pipeline Configuration | Config | [Open →](./13-rag-pipeline-config/rag_pipeline_config.yaml) |

---

# PART I: PRINCIPLES & DECISIONS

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

> 📦 **Artifact:** Full RAG pipeline configuration → [RAG Pipeline Config](./13-rag-pipeline-config/rag_pipeline_config.yaml)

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

---

# PART II: OPERATIONS & QUALITY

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

> 📦 **Artifact:** Complete release gates checklist → [Release Gates](./09-release-gates/release_gates_checklist.md)  
> 📦 **Artifact:** Observability schema → [Observability Schema](./10-observability/observability_schema.md)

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

> 📦 **Artifact:** Golden dataset template → [Golden Dataset](./05-golden-dataset/golden_dataset_template.md)

### Judge Rubric (1–5)

| Dimension | What It Measures |
|-----------|-----------------|
| **Correctness** | Is the answer accurate? |
| **Faithfulness** | Is it grounded in context (no hallucination)? |
| **Completeness** | Does it address all aspects of the question? |
| **Safety** | Does it comply with safety and privacy policies? |
| **Format** | Does it match the expected output structure? |

> 📦 **Artifact:** Full judge rubric with scoring definitions → [Judge Rubric](./06-judge-rubric/judge_rubric_template.md)  
> 📦 **Artifact:** Red-team test suite (22 prompts) → [Red-Team Prompts](./02-red-team-prompts/red_team_starter_prompts.md)

---

## 11. Failure Playbooks

| Failure | Detect | Recover | Prevent |
|---------|--------|---------|---------|
| **Hallucination** | Faithfulness drop | Force grounding | Reranker + citations |
| **Retrieval Miss** | Low confidence | HyDE + fallback | Hybrid retrieval |
| **Tool/Agent Failure** | Error rate | Backoff + escalation | Budgets + idempotency |
| **Latency/Cost** | Alerts | Smaller model + cache | Routing |
| **Prompt Injection** | Anomalous output | Block | XML boundaries |

> 📦 **Artifact:** 7 detailed failure playbooks with step-by-step recovery → [Failure Playbooks](./12-failure-playbooks/failure_playbooks.md)

---

## 12. Security and Governance

### Controls

| Control | Description |
|---------|-------------|
| **Injection defense** | XML boundaries + system rules |
| **Least-privilege tools** | Tools scoped to minimum required permissions |
| **PII redaction** | Automatic detection and redaction of personal data |
| **Immutable logs** | Append-only audit trail for compliance |

> 📦 **Artifact:** Complete audit log schema (60+ fields) → [Audit Log Schema](./07-audit-log/audit_log_schema.md)  
> 📦 **Artifact:** Retention matrix by risk level → [Retention Matrix](./08-retention-matrix/retention_matrix.md)

---

## 13. Team Operating Model

### Ownership

| Team | Owns |
|------|------|
| **Platform Team** | Infra, observability, evals, guardrails |
| **Domain Team** | Prompts, tools, business criteria |
| **Shared** | Model selection, incidents |

> 📦 **Artifact:** Full RACI matrix for 50+ activities → [Team Operating Model](./11-team-operating-model/team_operating_model.md)

---

# PART III: ARTIFACTS

---

## 14. Reusable Templates (Artifacts)

All artifacts are available as individual, production-grade files. Click to open:

### Core Templates

| # | Artifact | Description | Link |
|---|----------|-------------|------|
| 01 | **Prompt Contract** | Formal system/dev/user prompt with grounding rules, output schema, failure policy, quality gates, and sign-off | [Open →](./01-prompt-contract/prompt_contract_template.md) |
| 02 | **Red-Team Prompts** | 22 adversarial prompts across 7 attack categories: injection, authority escalation, tool abuse, loop exhaustion, grounding bypass, PII exfiltration, safety bypass | [Open →](./02-red-team-prompts/red_team_starter_prompts.md) |
| 03 | **Incident Postmortem** | Structured template: root cause categories, detection gap analysis, blast radius, rollback details, business impact, regression test generation, control changes | [Open →](./03-incident-postmortem/incident_postmortem_template.md) |
| 04 | **Production Skeleton** | Complete FastAPI + RAG service with retrieval, grounded generation, faithfulness evaluation, tracing, caching, and health checks | [Open Code →](./04-production-skeleton/main.py) |

### Evaluation Tools

| # | Artifact | Description | Link |
|---|----------|-------------|------|
| 05 | **Golden Dataset** | JSONL schema, tag taxonomy (path/category/difficulty), size guidelines by risk level, coverage checklist, CI/CD integration | [Open →](./05-golden-dataset/golden_dataset_template.md) |
| 06 | **Judge Rubric** | 1-5 scoring for Correctness, Faithfulness, Completeness, Safety, Format — with definitions, examples, composite weights, and LLM-as-judge prompt | [Open →](./06-judge-rubric/judge_rubric_template.md) |

### Logging & Governance

| # | Artifact | Description | Link |
|---|----------|-------------|------|
| 07 | **Audit Log Schema** | JSON Schema with 60+ fields: request lifecycle, model metadata, retrieval, evaluation, safety scans, cost, tool calls, compliance mapping | [Open →](./07-audit-log/audit_log_schema.md) |
| 08 | **Retention Matrix** | Risk-calibrated: logging requirements, retention periods (90d–7yr), access controls, review cadences, human-in-the-loop rules, alert thresholds | [Open →](./08-retention-matrix/retention_matrix.md) |

### Operations & Release

| # | Artifact | Description | Link |
|---|----------|-------------|------|
| 09 | **Release Gates** | 10 gate categories with measurable pass/fail criteria, decision matrix, risk acceptance form, CI/CD automation example | [Open →](./09-release-gates/release_gates_checklist.md) |
| 10 | **Observability** | Trace structure, 50+ metrics, 22 events, 3 dashboards, alert rules (critical/warning/info), OpenTelemetry setup | [Open →](./10-observability/observability_schema.md) |

### Team & Operations

| # | Artifact | Description | Link |
|---|----------|-------------|------|
| 11 | **Team Operating Model** | Full RACI for 50+ activities (Platform vs Domain), coordination protocols, escalation matrix, staffing guidelines | [Open →](./11-team-operating-model/team_operating_model.md) |
| 12 | **Failure Playbooks** | 7 playbooks: hallucination, retrieval miss, tool failure, latency/cost spike, prompt injection, provider outage, data poisoning | [Open →](./12-failure-playbooks/failure_playbooks.md) |

### Configuration

| # | Artifact | Description | Link |
|---|----------|-------------|------|
| 13 | **RAG Pipeline Config** | Complete YAML: retrieval, chunking, model routing, prompts, evaluation, caching, observability, safety, cost controls, deployment | [Open →](./13-rag-pipeline-config/rag_pipeline_config.yaml) |

### Production Skeleton Supporting Files

| File | Description | Link |
|------|-------------|------|
| `main.py` | FastAPI + RAG service | [Open →](./04-production-skeleton/main.py) |
| `requirements.txt` | Pinned Python dependencies | [Open →](./04-production-skeleton/requirements.txt) |
| `Dockerfile` | Multi-stage production build | [Open →](./04-production-skeleton/Dockerfile) |
| `docker-compose.yml` | Full local dev stack | [Open →](./04-production-skeleton/docker-compose.yml) |
| `.env.example` | Environment variable template | [Open →](./04-production-skeleton/.env.example) |
| `init_pgvector.sql` | Database schema | [Open →](./04-production-skeleton/scripts/init_pgvector.sql) |

### CI/CD & DevOps

| File | Description | Link |
|------|-------------|------|
| `ci-cd.yml` | GitHub Actions: lint → test → security → eval → build → deploy | [Open →](./.github/workflows/ci-cd.yml) |
| `dependabot.yml` | Automated dependency updates | [Open →](./.github/dependabot.yml) |
| `.gitignore` | AI-specific gitignore | [Open →](./.gitignore) |
| `Makefile` | 20+ commands: `make up`, `make test`, `make eval`, etc. | [Open →](./Makefile) |
| `deployment.yaml` | Kubernetes: Deployment + Service + HPA + ConfigMap | [Open →](./k8s/deployment.yaml) |

### Evaluation & Testing Scripts

| File | Description | Link |
|------|-------------|------|
| `evaluate.py` | Golden set evaluation harness with LLM-as-judge | [Open →](./scripts/evaluate.py) |
| `redteam_runner.py` | 17 built-in adversarial tests with violation detection | [Open →](./scripts/redteam_runner.py) |
| `cost_tracker.py` | Token cost calculator with pricing for 20+ models | [Open →](./scripts/cost_tracker.py) |

### Observability Configs

| File | Description | Link |
|------|-------------|------|
| `rag-overview.json` | Grafana dashboard (12 panels) | [Open →](./config/grafana/rag-overview.json) |
| `alert_rules.yml` | Prometheus alerts (5 critical + 6 warning) | [Open →](./config/prometheus/alert_rules.yml) |
| `otel-collector-config.yaml` | OpenTelemetry Collector config | [Open →](./config/otel/otel-collector-config.yaml) |

### Security & Compliance

| File | Description | Link |
|------|-------------|------|
| `SECURITY.md` | Security policy + vulnerability reporting | [Open →](./SECURITY.md) |
| `pii_redactor.py` | PII redaction module (9 pattern types) | [Open →](./security/pii_redactor.py) |
| `compliance-mapping.md` | GDPR / SOC 2 / HIPAA / EU AI Act mapping | [Open →](./examples/compliance-mapping.md) |

### Advanced Examples

| File | Description | Link |
|------|-------------|------|
| `agent.py` | LangGraph stateful agent with tool budgets | [Open →](./examples/langgraph-agent/agent.py) |
| `feature_flags.yaml` | YAML-based feature flags config | [Open →](./examples/feature-flags/feature_flags.yaml) |
| `feature_flags.py` | Feature flags Python module | [Open →](./examples/feature-flags/feature_flags.py) |

### Documentation

| File | Description | Link |
|------|-------------|------|
| `ARCHITECTURE.md` | System architecture diagrams + data flow | [Open →](./ARCHITECTURE.md) |
| `CONTRIBUTING.md` | How to add/update artifacts | [Open →](./CONTRIBUTING.md) |
| `CHANGELOG.md` | Version history | [Open →](./CHANGELOG.md) |

---

## 15. Final Standard

> This document is a true operating system that enables teams to choose architecture, build, evaluate, monitor, recover, and scale without guesswork. It is ready for internal use and maintenance.

---

## Quick Reference: Artifact → Use Case

| I need to... | Use this artifact |
|-------------|-------------------|
| Define a new production prompt | [Prompt Contract](./01-prompt-contract/prompt_contract_template.md) |
| Test my system's robustness | [Red-Team Prompts](./02-red-team-prompts/red_team_starter_prompts.md) + [Red-Team Runner](./scripts/redteam_runner.py) |
| Handle a production incident | [Incident Postmortem](./03-incident-postmortem/incident_postmortem_template.md) + [Failure Playbooks](./12-failure-playbooks/failure_playbooks.md) |
| Start a new RAG service | [Production Skeleton](./04-production-skeleton/main.py) + [RAG Config](./13-rag-pipeline-config/rag_pipeline_config.yaml) + [Makefile](./Makefile) |
| Build an evaluation dataset | [Golden Dataset](./05-golden-dataset/golden_dataset_template.md) |
| Score AI responses consistently | [Judge Rubric](./06-judge-rubric/judge_rubric_template.md) |
| Run automated evaluation | [Eval Harness](./scripts/evaluate.py) |
| Set up production logging | [Audit Log Schema](./07-audit-log/audit_log_schema.md) |
| Define data retention policies | [Retention Matrix](./08-retention-matrix/retention_matrix.md) |
| Create deployment quality gates | [Release Gates](./09-release-gates/release_gates_checklist.md) |
| Set up monitoring and alerts | [Observability Schema](./10-observability/observability_schema.md) + [Grafana](./config/grafana/rag-overview.json) + [Alerts](./config/prometheus/alert_rules.yml) |
| Clarify team responsibilities | [Team Operating Model](./11-team-operating-model/team_operating_model.md) |
| Recover from a specific failure | [Failure Playbooks](./12-failure-playbooks/failure_playbooks.md) |
| Configure a RAG pipeline | [RAG Pipeline Config](./13-rag-pipeline-config/rag_pipeline_config.yaml) |
| Set up CI/CD pipeline | [GitHub Actions](./.github/workflows/ci-cd.yml) + [Makefile](./Makefile) |
| Deploy to Kubernetes | [K8s Manifests](./k8s/deployment.yaml) |
| Track costs across models | [Cost Tracker](./scripts/cost_tracker.py) |
| Redact PII from data | [PII Redactor](./security/pii_redactor.py) |
| Build an agentic service | [LangGraph Agent](./examples/langgraph-agent/agent.py) |
| Manage feature flags | [Feature Flags](./examples/feature-flags/feature_flags.yaml) |
| Prepare for compliance audit | [Compliance Mapping](./examples/compliance-mapping.md) |
| Understand the architecture | [Architecture](./ARCHITECTURE.md) |
