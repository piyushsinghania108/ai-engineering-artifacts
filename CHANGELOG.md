# Changelog

All notable changes to this artifact collection are documented in this file.

Format: [Keep a Changelog](https://keepachangelog.com/en/1.0.0/)

---

## [1.0.0] — 2026-07-09

### Added — Core Artifacts (Batch 1)

- **01-prompt-contract/** — Formal prompt contract template with grounding rules, output schema, failure policy, quality gates, and version history
- **02-red-team-prompts/** — 22 adversarial prompts across 7 attack categories (injection, authority escalation, tool abuse, loop exhaustion, grounding bypass, PII exfiltration, safety bypass)
- **03-incident-postmortem/** — Structured incident postmortem template with root cause categories, detection gap analysis, blast radius, rollback details, business impact, regression test generation, and control changes
- **04-production-skeleton/** — Complete FastAPI + RAG service with retrieval, grounded generation, faithfulness evaluation, tracing, caching, health checks, Dockerfile, docker-compose, requirements.txt, .env.example, and database schema
- **05-golden-dataset/** — Golden dataset template with JSONL schema, tag taxonomy, size guidelines by risk level, coverage checklist, and CI/CD integration
- **06-judge-rubric/** — 1-5 scoring rubric for Correctness, Faithfulness, Completeness, Safety, Format with definitions, examples, composite weights, passing thresholds, and LLM-as-judge prompt
- **07-audit-log/** — Complete JSON Schema with 60+ fields for production audit logging covering request lifecycle, model metadata, retrieval, evaluation, safety scans, cost, tool calls, and compliance mapping
- **08-retention-matrix/** — Risk-calibrated retention matrix with logging requirements, retention periods, access controls, review cadences, human-in-the-loop rules, and alerting thresholds
- **09-release-gates/** — 10 release gate categories with measurable pass/fail criteria, decision matrix, risk acceptance form, and CI/CD automation example
- **10-observability/** — Observability schema with trace structure, 50+ metrics, 22 events, 3 dashboard definitions, alert rules, and OpenTelemetry setup
- **11-team-operating-model/** — Full RACI matrix for 50+ activities split between Platform and Domain teams, plus coordination protocols, escalation matrix, and staffing guidelines
- **12-failure-playbooks/** — 7 detailed failure playbooks (hallucination, retrieval miss, tool failure, latency/cost spike, prompt injection, provider outage, data poisoning) with detection, recovery, and prevention
- **13-rag-pipeline-config/** — Complete YAML configuration for production RAG pipeline covering retrieval, chunking, model routing, prompts, evaluation, caching, observability, safety, cost controls, and deployment

### Added — Integrated Cheatsheet

- **Elite_AI_Engineering_Cheatsheet_Integrated.md** — Comprehensive cheatsheet with all 15 sections, 32 clickable artifact links, table of contents, and quick reference matrix

### Added — Infrastructure & DevOps (Batch 2)

- **.gitignore** — AI-specific gitignore covering Python, secrets, Docker, Terraform, ML artifacts, and evaluation results
- **Makefile** — 20+ common commands for development, testing, evaluation, deployment, and cleanup
- **.github/workflows/ci-cd.yml** — Full CI/CD pipeline with 7 stages: lint → test → security → eval gates → build → deploy staging → deploy production
- **.github/dependabot.yml** — Automated dependency updates for Python, GitHub Actions, and Docker

### Added — Evaluation & Testing

- **scripts/evaluate.py** — Complete evaluation harness that runs golden set, scores with LLM-as-judge or heuristic fallback, and produces pass/fail reports
- **scripts/redteam_runner.py** — Red-team test runner with 17 built-in adversarial tests, violation detection, and severity-based reporting
- **scripts/cost_tracker.py** — Cost tracking module with pricing for 20+ models, budget management, and cost breakdown calculation

### Added — Observability & Monitoring

- **config/grafana/rag-overview.json** — Grafana dashboard with 12 panels: request rate, error rate, latency percentiles, faithfulness, retrieval/generation latency, cost, cache hit rate, UNKNOWN rate, safety blocks, chunks, and token usage
- **config/prometheus/alert_rules.yml** — Prometheus alert rules with 11 alerts: 5 critical (error rate, service down, budget, PII, prompt disclosure) + 6 warning (latency, faithfulness, retrieval, injection, UNKNOWN, cost anomaly)
- **config/otel/otel-collector-config.yaml** — OpenTelemetry Collector config with receivers, processors (batch, memory limiter, resource, PII hashing), exporters (Jaeger, Prometheus, file), and pipeline definitions

### Added — Deployment

- **k8s/deployment.yaml** — Kubernetes manifests including Deployment (3 replicas, rolling update, probes, resource limits, topology spread), Service, HPA (2-20 replicas), ConfigMap, and ServiceAccount

### Added — Security & Compliance

- **SECURITY.md** — Security policy with vulnerability reporting process, response timelines, and security measures documentation
- **security/pii_redactor.py** — Reusable PII redaction module with 9 pattern types (email, phone, SSN, credit card, IP, DOB, API key, JWT, AWS key), scan results, and dict redaction

### Added — Documentation

- **README.md** — Project overview with directory structure, usage guide, artifact summary table, and principles
- **ARCHITECTURE.md** — System architecture with ASCII diagrams for overview, data flow, component inventory, and security boundaries
- **CONTRIBUTING.md** — Contribution guide with artifact standards, version rules, quality checklist, and directory structure
- **CHANGELOG.md** — This file
