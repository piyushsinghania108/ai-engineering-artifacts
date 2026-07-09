# AI Engineering Artifacts — Production-Grade Templates

> **Source:** Elite AI Engineering Cheatsheet — Zero to Enterprise Production Mastery (100/100 Edition)  
> **Version:** 1.0.0 | Created: 2026-07-09  
> **Purpose:** Copy-paste-ready, production-grade assets for building, operating, and governing AI systems.

---

## Directory Structure

```
ai-engineering-artifacts/
│
├── 01-prompt-contract/
│   └── prompt_contract_template.md      # Formal prompt contract with grounding rules, schema, safety policy
│
├── 02-red-team-prompts/
│   └── red_team_starter_prompts.md      # 22 adversarial prompts across 7 attack categories
│
├── 03-incident-postmortem/
│   └── incident_postmortem_template.md  # Structured postmortem with blast radius, rollback, control changes
│
├── 04-production-skeleton/
│   ├── main.py                          # FastAPI + RAG service with retrieval, generation, eval, tracing
│   ├── requirements.txt                 # Pinned Python dependencies
│   ├── Dockerfile                       # Multi-stage production Docker build
│   ├── docker-compose.yml               # Local dev stack (app + pgvector + Redis + OTEL + Prometheus + Grafana)
│   ├── .env.example                     # Environment variable template
│   └── scripts/
│       └── init_pgvector.sql            # Database schema for vector store + audit logs + feedback
│
├── 05-golden-dataset/
│   └── golden_dataset_template.md       # Dataset structure, schema, tag taxonomy, size guidelines, CI integration
│
├── 06-judge-rubric/
│   └── judge_rubric_template.md         # 1-5 scoring rubric for correctness, faithfulness, completeness, safety, format
│
├── 07-audit-log/
│   └── audit_log_schema.md             # Complete JSON schema with 60+ fields for production audit logging
│
├── 08-retention-matrix/
│   └── retention_matrix.md             # Logging, review, retention, and access requirements by risk level
│
├── 09-release-gates/
│   └── release_gates_checklist.md       # 10 gate categories with measurable pass/fail criteria
│
├── 10-observability/
│   └── observability_schema.md          # Traces, 50+ metrics, 22 events, dashboards, alert rules
│
├── 11-team-operating-model/
│   └── team_operating_model.md          # Full RACI matrix for Platform vs Domain team ownership
│
├── 12-failure-playbooks/
│   └── failure_playbooks.md             # 7 playbooks: hallucination, retrieval, tools, latency, injection, outage, poisoning
│
└── 13-rag-pipeline-config/
    └── rag_pipeline_config.yaml         # Complete YAML config for production RAG pipeline
```

---

## How to Use These Artifacts

### For a New Project

1. **Start with `04-production-skeleton/`** — Clone, configure `.env`, and run with `docker compose up`.
2. **Define your prompt contract** using `01-prompt-contract/` as the template.
3. **Build your golden dataset** following `05-golden-dataset/` guidelines.
4. **Configure your pipeline** using `13-rag-pipeline-config/` as a starting point.
5. **Set up observability** per `10-observability/` schema.
6. **Define team ownership** using `11-team-operating-model/` RACI.

### For an Existing System

1. **Audit your prompts** against `01-prompt-contract/` — fill in missing sections.
2. **Run the red-team suite** from `02-red-team-prompts/` in staging.
3. **Implement the audit log schema** from `07-audit-log/` in your logging pipeline.
4. **Set up release gates** from `09-release-gates/` in your CI/CD.
5. **Create failure playbooks** from `12-failure-playbooks/` for your on-call team.

### For an Incident

1. **Use `03-incident-postmortem/`** template immediately.
2. **Reference `12-failure-playbooks/`** for the relevant failure type.
3. **Add regression test cases** to your golden dataset per `05-golden-dataset/`.

---

## Artifact Summary

| # | Artifact | Type | Lines | Key Benefit |
|---|----------|------|-------|-------------|
| 01 | Prompt Contract | Template | ~200 | Formalize every production prompt |
| 02 | Red-Team Prompts | Test Suite | ~500 | 22 adversarial tests across 7 categories |
| 03 | Incident Postmortem | Template | ~350 | Structured incident analysis and prevention |
| 04 | Production Skeleton | Code | ~800+ | Working FastAPI + RAG service with all hooks |
| 05 | Golden Dataset | Guide | ~350 | Build evaluation datasets that catch regressions |
| 06 | Judge Rubric | Rubric | ~300 | Standardized 1-5 scoring across 5 dimensions |
| 07 | Audit Log | Schema | ~450 | 60+ fields for complete request traceability |
| 08 | Retention Matrix | Policy | ~200 | Risk-calibrated logging and retention rules |
| 09 | Release Gates | Checklist | ~350 | 10 categories of measurable deployment criteria |
| 10 | Observability | Schema | ~500 | Traces, metrics, events, dashboards, alerts |
| 11 | Team Model | RACI | ~300 | Clear Platform vs Domain ownership |
| 12 | Failure Playbooks | Playbook | ~500 | 7 failure types with detection, recovery, prevention |
| 13 | RAG Config | Config | ~350 | Complete YAML for production RAG pipeline |

---

## Principles Behind These Artifacts

1. **Evaluation before production** — Every artifact includes quality gates.
2. **Observability by design** — Every component emits traces, metrics, and events.
3. **Security by default** — Safety, PII handling, and injection defense are built in, not bolted on.
4. **Measurable thresholds** — No vague "should be good." Every criterion has a number.
5. **Incident-driven improvement** — Every failure produces a regression test and a playbook update.
6. **Team clarity** — No ambiguity about who owns what.

---

## Contributing

When adding or modifying artifacts:

1. Follow the existing structure and formatting.
2. Include version numbers and dates.
3. Provide examples alongside templates.
4. Keep thresholds configurable (don't hardcode business-specific values in templates).
5. Update this README with any new artifacts.

---

## License

Internal use. Adapt freely for your organization's needs.
