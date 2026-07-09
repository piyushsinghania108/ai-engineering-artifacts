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

### Cheatsheet Sections

| Section | Topics | Link |
|---------|--------|------|
| **1. Principles & Decisions** | AI Stack Taxonomy, Architecture Decision Record, Foundations & Mindset, Classical ML/DL | [Open →](01-principles.md) |
| **2. LLM & Inference** | LLMs, RAG & Knowledge Systems, Fine-Tuning, Agents & Orchestration | [Open →](02-llm-inference.md) |
| **3. Operations & Quality** | MLOps/LLMOps, Evaluation & Testing | [Open →](03-operations.md) |
| **4. Governance & Teams** | Failure Playbooks, Security & Governance, Team Operating Model | [Open →](04-governance.md) |
| **5. Artifacts & Quick Reference** | All artifact links, Quick Reference matrix | [Open →](05-artifacts.md) |

### All Artifacts (Direct Links)

| # | Artifact | Link |
|---|----------|------|
| 01 | Prompt Contract Template | [Open →](../../templates/prompt-contract/TEMPLATE.md) |
| 02 | Red-Team Starter Prompts (22 tests) | [Open →](../../templates/red-team/RED_TEAM_PROMPTS.md) |
| 03 | Incident Postmortem Template | [Open →](../../templates/postmortem/TEMPLATE.md) |
| 04 | Golden Dataset Template + Samples | [Open →](../../templates/golden-dataset/TEMPLATE.md) |
| 05 | Judge Rubric (1-5 scoring) | [Open →](../../templates/judge-rubric/RUBRIC.md) |
| 06 | Audit Log Schema (60+ fields) | [Open →](../../templates/audit-log/SCHEMA.md) |
| 07 | Retention Matrix | [Open →](../../templates/retention-matrix/MATRIX.md) |
| 08 | Release Gates Checklist | [Open →](../../templates/release-gates/CHECKLIST.md) |
| 09 | Observability Schema | [Open →](../../templates/observability/SCHEMA.md) |
| 10 | Team Operating Model (RACI) | [Open →](../../templates/team-model/RACI.md) |
| 11 | Failure Playbooks (7 playbooks) | [Open →](../../templates/failure-playbooks/PLAYBOOKS.md) |
| 12 | RAG Pipeline Configuration | [Open →](../../config/rag-pipeline.yaml) |
| 13 | Production Skeleton (FastAPI + RAG) | [Open →](../../service/main.py) |

### Supporting Files

| Category | Files | Link |
|----------|-------|------|
| **Scripts** | evaluate.py, redteam_runner.py, cost_tracker.py | [Open →](../../scripts/) |
| **Config** | RAG pipeline, feature flags, Grafana, Prometheus, OTEL | [Open →](../../config/) |
| **Deploy** | Dockerfile, docker-compose, K8s manifests | [Open →](../../deploy/) |
| **Security** | PII redactor, security policy, compliance mapping | [Open →](../../security/) |
| **Examples** | LangGraph agent, feature flags module | [Open →](../../examples/) |
| **Docs** | Architecture, contributing, changelog | [Open →](../) |
