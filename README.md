<h1 align="center">Elite AI Engineering Artifacts</h1>
<p align="center"><strong>Zero to Enterprise Production Mastery — Production-Grade Template Kit</strong></p>
<p align="center">
  <a href="LICENSE"><img src="https://img.shields.io/badge/License-MIT-blue.svg" alt="MIT License"></a>
  <a href="CHANGELOG.md"><img src="https://img.shields.io/badge/version-v1.0.0-green.svg" alt="v1.0.0"></a>
  <img src="https://img.shields.io/badge/files-43-orange.svg" alt="43 files">
  <img src="https://img.shields.io/badge/artifacts-13-purple.svg" alt="13 artifacts">
</p>

<p align="center">
A complete operating system for building, evaluating, deploying, governing, and scaling reliable AI systems in production.<br>
<strong>43 files · 13 artifacts · 7 categories · 100% production-ready</strong>
</p>

---

## Quick Start

```bash
git clone https://github.com/piyushsinghania108/ai-engineering-artifacts.git
cd ai-engineering-artifacts
make up   # Start local stack: app + pgvector + redis + otel + prometheus + grafana
```

**Entry point:** Start with [`docs/cheatsheet/README.md`](docs/cheatsheet/README.md) — the integrated cheatsheet with 52 clickable links to every artifact.

---

## Repository Structure

```
ai-engineering-artifacts/
│
├── .github/
│   ├── workflows/ci-cd.yml          # GitHub Actions: lint → test → security → eval → build → deploy
│   └── dependabot.yml               # Automated dependency updates
│
├── docs/                             # 📚 All documentation
│   ├── cheatsheet/                   # Integrated cheatsheet (split into sections)
│   │   ├── README.md                 # Hub with table of contents + 52 links
│   │   ├── 01-principles.md          # Sections 1-4: Taxonomy, ADR, Mindset, ML/DL
│   │   ├── 02-llm-inference.md       # Sections 5-8: LLMs, RAG, Fine-tuning, Agents
│   │   ├── 03-operations.md          # Sections 9-10: MLOps, Evaluation
│   │   ├── 04-governance.md          # Sections 11-13: Failure, Security, Teams
│   │   └── 05-artifacts.md           # Section 14: All artifact links + quick reference
│   └── architecture.md               # System diagrams + data flow
│
├── templates/                        # 📋 All reusable templates (13 artifacts)
│   ├── prompt-contract/
│   │   └── TEMPLATE.md               # Formal prompt contract with grounding rules
│   ├── red-team/
│   │   └── RED_TEAM_PROMPTS.md       # 22 adversarial prompts across 7 categories
│   ├── postmortem/
│   │   └── TEMPLATE.md               # Structured incident postmortem
│   ├── golden-dataset/
│   │   ├── TEMPLATE.md               # Dataset structure + tag taxonomy
│   │   └── samples/
│   │       ├── happy_paths.jsonl      # 17 sample golden examples
│   │       └── metadata.json          # Dataset metadata
│   ├── judge-rubric/
│   │   └── RUBRIC.md                 # 1-5 scoring for 5 dimensions
│   ├── audit-log/
│   │   └── SCHEMA.md                 # 60+ field JSON schema
│   ├── retention-matrix/
│   │   └── MATRIX.md                 # Risk-calibrated retention policies
│   ├── release-gates/
│   │   └── CHECKLIST.md              # 10 gate categories with pass/fail criteria
│   ├── observability/
│   │   └── SCHEMA.md                 # Traces, metrics, events, dashboards, alerts
│   ├── team-model/
│   │   └── RACI.md                   # RACI for 50+ activities
│   └── failure-playbooks/
│       └── PLAYBOOKS.md              # 7 failure playbooks with step-by-step recovery
│
├── config/                           # ⚙️ All configuration files
│   ├── rag-pipeline.yaml             # Complete RAG pipeline config
│   ├── feature-flags.yaml            # Feature flags with env var overrides
│   ├── grafana/rag-overview.json     # 12-panel Grafana dashboard
│   ├── prometheus/alert_rules.yml    # 11 alert rules (5 critical + 6 warning)
│   └── otel/otel-collector-config.yaml # OpenTelemetry Collector config
│
├── scripts/                          # 🔧 Executable scripts
│   ├── evaluate.py                   # Golden set evaluation harness (LLM-as-judge)
│   ├── redteam_runner.py             # 17 built-in adversarial tests
│   └── cost_tracker.py               # Cost calculator for 20+ models
│
├── service/                          # 🚀 Production skeleton (FastAPI + RAG)
│   ├── main.py                       # Full RAG service with retrieval, generation, eval, tracing
│   ├── requirements.txt              # Pinned Python dependencies
│   ├── Dockerfile                    # Multi-stage production build
│   └── .env.example                  # Environment variable template
│
├── deploy/                           # 🐳 Deployment manifests
│   ├── docker/
│   │   ├── docker-compose.yml        # Full local stack (6 services)
│   │   └── init_pgvector.sql         # Database schema
│   └── k8s/
│       └── deployment.yaml           # K8s Deployment + Service + HPA + ConfigMap
│
├── security/                         # 🔒 Security & compliance
│   ├── SECURITY.md                   # Security policy + vulnerability reporting
│   ├── pii_redactor.py               # 9 PII pattern types
│   └── COMPLIANCE_MAPPING.md         # GDPR / SOC 2 / HIPAA / EU AI Act
│
├── examples/                         # 📖 Advanced examples
│   ├── langgraph-agent/agent.py      # Stateful agent with tool budgets
│   └── feature-flags/                # Feature flag system
│       ├── feature_flags.py
│       └── feature_flags.yaml
│
├── README.md                         # ← You are here
├── Makefile                          # 20+ commands (make up, make test, make eval, etc.)
├── CHANGELOG.md                      # Version history
├── CONTRIBUTING.md                   # How to contribute
├── ARCHITECTURE.md                   # System architecture diagrams
└── LICENSE                           # MIT License
```

---

## All Artifacts at a Glance

| # | Artifact | Location | Description |
|---|----------|----------|-------------|
| 01 | Prompt Contract | [`templates/prompt-contract/`](templates/prompt-contract/TEMPLATE.md) | Formal system/dev/user prompt with grounding rules, output schema, failure policy |
| 02 | Red-Team Prompts | [`templates/red-team/`](templates/red-team/RED_TEAM_PROMPTS.md) | 22 adversarial tests across 7 attack categories |
| 03 | Incident Postmortem | [`templates/postmortem/`](templates/postmortem/TEMPLATE.md) | Structured postmortem with blast radius, rollback, regression tests |
| 04 | Golden Dataset | [`templates/golden-dataset/`](templates/golden-dataset/TEMPLATE.md) | Dataset template + 17 sample examples |
| 05 | Judge Rubric | [`templates/judge-rubric/`](templates/judge-rubric/RUBRIC.md) | 1-5 scoring for Correctness, Faithfulness, Completeness, Safety, Format |
| 06 | Audit Log | [`templates/audit-log/`](templates/audit-log/SCHEMA.md) | 60+ field JSON schema for request traceability |
| 07 | Retention Matrix | [`templates/retention-matrix/`](templates/retention-matrix/MATRIX.md) | Risk-calibrated logging, retention, access controls |
| 08 | Release Gates | [`templates/release-gates/`](templates/release-gates/CHECKLIST.md) | 10 gate categories with measurable pass/fail criteria |
| 09 | Observability | [`templates/observability/`](templates/observability/SCHEMA.md) | 50+ metrics, 22 events, dashboards, alert rules |
| 10 | Team Model | [`templates/team-model/`](templates/team-model/RACI.md) | RACI for 50+ activities (Platform vs Domain) |
| 11 | Failure Playbooks | [`templates/failure-playbooks/`](templates/failure-playbooks/PLAYBOOKS.md) | 7 playbooks with detection, recovery, prevention |
| 12 | RAG Pipeline Config | [`config/`](config/rag-pipeline.yaml) | Complete YAML for production RAG |
| 13 | Production Skeleton | [`service/`](service/main.py) | Working FastAPI + RAG + Docker + K8s |

---

## Quick Reference

| I need to... | Go here |
|-------------|---------|
| Start a new RAG service | [`service/`](service/) + [`config/rag-pipeline.yaml`](config/rag-pipeline.yaml) |
| Define a production prompt | [`templates/prompt-contract/`](templates/prompt-contract/TEMPLATE.md) |
| Test system robustness | [`templates/red-team/`](templates/red-team/RED_TEAM_PROMPTS.md) + [`scripts/redteam_runner.py`](scripts/redteam_runner.py) |
| Build an evaluation dataset | [`templates/golden-dataset/`](templates/golden-dataset/TEMPLATE.md) |
| Run automated evaluation | [`scripts/evaluate.py`](scripts/evaluate.py) |
| Score AI responses | [`templates/judge-rubric/`](templates/judge-rubric/RUBRIC.md) |
| Set up production logging | [`templates/audit-log/`](templates/audit-log/SCHEMA.md) |
| Set up monitoring | [`templates/observability/`](templates/observability/SCHEMA.md) + [`config/grafana/`](config/grafana/) |
| Handle an incident | [`templates/postmortem/`](templates/postmortem/TEMPLATE.md) + [`templates/failure-playbooks/`](templates/failure-playbooks/PLAYBOOKS.md) |
| Define team ownership | [`templates/team-model/`](templates/team-model/RACI.md) |
| Set up CI/CD | [`.github/workflows/ci-cd.yml`](.github/workflows/ci-cd.yml) |
| Deploy to Kubernetes | [`deploy/k8s/`](deploy/k8s/deployment.yaml) |
| Track costs | [`scripts/cost_tracker.py`](scripts/cost_tracker.py) |
| Redact PII | [`security/pii_redactor.py`](security/pii_redactor.py) |
| Prepare for compliance audit | [`security/COMPLIANCE_MAPPING.md`](security/COMPLIANCE_MAPPING.md) |
| Build an agent | [`examples/langgraph-agent/`](examples/langgraph-agent/agent.py) |

---

## Principles

1. **Evaluation before production** — Every artifact includes quality gates.
2. **Observability by design** — Every component emits traces, metrics, and events.
3. **Security by default** — Safety, PII handling, and injection defense are built in.
4. **Measurable thresholds** — Every criterion has a number.
5. **Incident-driven improvement** — Every failure produces a regression test.
6. **Team clarity** — No ambiguity about who owns what.

---

## Contributing

See [`CONTRIBUTING.md`](CONTRIBUTING.md) — fork, branch, add your artifact following the quality standards, update the cheatsheet, submit a PR.

## License

[MIT](LICENSE)
