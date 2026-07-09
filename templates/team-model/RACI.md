# Team Operating Model

> **Purpose:** Clear RACI-style ownership split for AI production systems.  
> **Usage:** Use this model to define responsibilities, avoid gaps, and ensure accountability.  
> **Version:** 1.0.0 | Last Updated: 2026-07-09

---

## Overview

Production AI systems require clear ownership across two team types:

- **Platform Team** — Owns infrastructure, tooling, shared services, and quality gates.
- **Domain Team** — Owns business logic, prompts, tools, domain-specific evaluation, and user experience.

Shared ownership areas require explicit coordination protocols.

---

## Team Definitions

### Platform Team

**Mission:** Build and maintain the AI platform that enables domain teams to ship reliable AI products quickly.

**Typical Roles:**
- AI Platform Engineer
- MLOps Engineer
- AI Infrastructure Engineer
- Observability Engineer
- AI Security Engineer

**Core Capabilities:**
- Vector store management and optimization
- Model serving infrastructure (vLLM, KServe)
- Evaluation framework and CI/CD integration
- Observability stack (tracing, metrics, logging)
- Security guardrails and safety systems
- Cost management and optimization
- Deployment automation (canary, blue-green)

### Domain Team

**Mission:** Build and maintain AI-powered products that solve business problems for users.

**Typical Roles:**
- Applied AI Engineer
- Prompt Engineer
- Domain Expert / Subject Matter Expert
- Product Manager
- QA Engineer (AI-focused)

**Core Capabilities:**
- Prompt design and optimization
- Domain-specific tool development
- Business evaluation criteria definition
- User experience design
- Golden dataset curation
- User feedback analysis

---

## RACI Matrix

### Legend

| Symbol | Meaning | Description |
|--------|---------|-------------|
| **R** | Responsible | Does the work. Hands-on execution. |
| **A** | Accountable | Ultimately answerable. Approves deliverables. |
| **C** | Consulted | Provides input before decisions are made. |
| **I** | Informed | Kept in the loop after decisions are made. |

---

### Infrastructure & Platform

| Activity | Platform Team | Domain Team | Notes |
|----------|:---:|:---:|-------|
| Vector store setup & maintenance | **R/A** | I | Platform owns, informs domain of capabilities |
| Model serving infrastructure | **R/A** | I | Includes vLLM, KServe, model routing |
| CI/CD pipeline for AI services | **R/A** | C | Domain team defines quality gates |
| Container orchestration (K8s) | **R/A** | I | Standard infrastructure |
| Cache layer management | **R/A** | C | Domain team advises on cache invalidation rules |
| Load balancing & traffic management | **R/A** | I | Includes canary, blue-green |
| Infrastructure monitoring | **R/A** | I | Dashboards shared with domain |
| Disaster recovery & backup | **R/A** | I | Platform owns DR plans |

### Observability & Monitoring

| Activity | Platform Team | Domain Team | Notes |
|----------|:---:|:---:|-------|
| Distributed tracing setup | **R/A** | I | OpenTelemetry instrumentation |
| Metrics collection & dashboards | **R/A** | C | Domain advises on business metrics |
| Alert rule configuration | **R** | **C** | Domain advises on business-specific alerts |
| Log aggregation & storage | **R/A** | I | Includes retention policies |
| Cost tracking infrastructure | **R/A** | C | Domain advises on attribution |
| On-call rotation (infrastructure) | **R/A** | I | Platform pages, domain informed |
| Operational runbooks | **R** | **C** | Domain contributes domain-specific sections |

### Evaluation & Quality

| Activity | Platform Team | Domain Team | Notes |
|----------|:---:|:---:|-------|
| Evaluation framework & tooling | **R/A** | C | Platform builds, domain advises on criteria |
| Golden dataset tooling | **R** | **R/A** | Domain owns content, platform owns tooling |
| Golden dataset curation | C | **R/A** | Domain team owns the actual test cases |
| Judge rubric definition | **R** | **R/A** | Collaborative — domain defines criteria |
| LLM-as-judge calibration | **R** | **C** | Platform runs calibration, domain validates |
| Automated regression in CI/CD | **R/A** | C | Platform integrates, domain defines thresholds |
| Red-team test suite | **R** | **C** | Platform runs, domain advises on domain attacks |
| Human evaluation coordination | C | **R/A** | Domain organizes, platform provides tools |
| Release gate enforcement | **R/A** | C | Platform enforces, domain agrees on criteria |

### Prompts & Business Logic

| Activity | Platform Team | Domain Team | Notes |
|----------|:---:|:---:|-------|
| Prompt design & optimization | C | **R/A** | Domain owns, platform advises on best practices |
| Prompt contract management | C | **R/A** | Domain defines, platform provides templates |
| System prompt versioning | I | **R/A** | Domain manages versions |
| Tool/function definitions | C | **R/A** | Domain defines tools for their use case |
| Tool security review | **R/A** | C | Platform reviews all new tools |
| Business logic & workflows | I | **R/A** | Domain fully owns business rules |
| User experience design | I | **R/A** | Domain fully owns UX |
| A/B testing of prompts | C | **R/A** | Domain designs experiments |

### Safety & Security

| Activity | Platform Team | Domain Team | Notes |
|----------|:---:|:---:|-------|
| Injection defense systems | **R/A** | C | Platform builds, domain advises on use case risks |
| PII detection & redaction | **R/A** | C | Platform implements, domain identifies PII types |
| Content policy enforcement | **R** | **R/A** | Platform enforces, domain defines policies |
| Safety model selection & tuning | **R/A** | C | Platform manages safety models |
| Security audit & pen testing | **R/A** | I | Platform coordinates with security team |
| Access control & auth | **R/A** | C | Platform implements, domain defines permissions |
| Incident response (security) | **R/A** | I | Platform leads, domain informed |
| Compliance documentation | **R** | **C** | Platform maintains, domain provides inputs |

### Data Management

| Activity | Platform Team | Domain Team | Notes |
|----------|:---:|:---:|-------|
| Document ingestion pipeline | **R/A** | C | Platform builds pipeline, domain provides documents |
| Data validation & quality checks | **R** | **R** | Shared — platform for schema, domain for content |
| Chunking strategy | C | **R/A** | Domain knows content best |
| Embedding model selection | **R/A** | C | Platform evaluates, domain approves for accuracy |
| Data freshness monitoring | **R** | **R/A** | Platform monitors, domain decides update frequency |
| Data retention & deletion | **R/A** | C | Platform implements, domain advises on requirements |
| Knowledge base versioning | **R** | **R/A** | Shared responsibility |

### Model Management

| Activity | Platform Team | Domain Team | Notes |
|----------|:---:|:---:|-------|
| Model evaluation & selection | **R** | **R/A** | Collaborative — platform tests, domain chooses |
| Model routing logic | **R/A** | C | Platform implements routing, domain advises on needs |
| Fine-tuning pipeline | **R** | **R/A** | Platform provides infra, domain owns data & criteria |
| Model version management | **R/A** | I | Platform manages versions & rollbacks |
| Cost optimization (model tier) | **R** | **R/A** | Collaborative — cost vs. quality tradeoffs |
| Model provider relationships | **R/A** | I | Platform manages provider contracts |

### Operations & Incident Management

| Activity | Platform Team | Domain Team | Notes |
|----------|:---:|:---:|-------|
| On-call rotation (AI service) | **R/A** | **C** | Platform primary, domain secondary |
| Incident detection | **R/A** | **R** | Both responsible — automated + domain expertise |
| Incident mitigation | **R** | **C** | Platform executes, domain advises on business impact |
| Incident postmortem | **R** | **R** | Joint responsibility — both contribute |
| Postmortem action items | **R/A** (platform items) | **R/A** (domain items) | Each team owns their action items |
| Rollback execution | **R/A** | I | Platform executes rollbacks |
| Production monitoring (daily) | **R** | **R** | Both monitor — different aspects |

---

## Coordination Protocols

### Weekly Sync

| Agenda Item | Owner | Duration |
|-------------|-------|----------|
| Quality metrics review (faithfulness, errors) | Platform | 10 min |
| Business metrics review (user feedback, usage) | Domain | 10 min |
| Upcoming releases & changes | Both | 10 min |
| Open issues & blockers | Both | 15 min |
| Action items review | Both | 5 min |

### Incident Response Protocol

| Phase | Platform Role | Domain Role |
|-------|---------------|-------------|
| Detection | Automated alerting | User feedback monitoring |
| Triage | Technical root cause | Business impact assessment |
| Mitigation | Execute rollback/fix | Communicate with users |
| Resolution | Implement fix | Validate business logic |
| Postmortem | Technical analysis | Business impact analysis |
| Prevention | Implement technical controls | Update evaluation criteria |

### Release Coordination

| Stage | Platform Action | Domain Action |
|-------|-----------------|---------------|
| Planning | Define infrastructure needs | Define business requirements |
| Development | Build platform features | Build prompts, tools, workflows |
| Testing | Run automated gates | Run business evaluation |
| Staging | Deploy & monitor | Validate business behavior |
| Production | Deploy & observe | Monitor user experience |
| Post-release | Monitor technical metrics | Monitor business metrics |

---

## Escalation Matrix

| Issue Type | First Responder | Escalation Path |
|------------|-----------------|-----------------|
| Infrastructure outage | Platform on-call | Platform Lead → VP Engineering |
| Model quality degradation | Domain on-call | Domain Lead → Product Owner |
| Security incident | Platform security on-call | Security Lead → CISO |
| Cost overrun | Platform lead | Finance → VP Engineering |
| Compliance issue | Platform compliance | Legal → DPO → CISO |
| User-facing bug | Domain on-call | Domain Lead → Product Owner |
| Data quality issue | Domain on-call | Domain Lead → Data Lead |

---

## Staffing Guidelines

| Team Size (Domain) | Platform Support Model | Recommended Ratio |
|--------------------|----------------------|-------------------|
| 1-3 domain engineers | Shared platform team | 1 platform : 5-8 domain |
| 4-8 domain engineers | Dedicated platform engineer | 1 platform : 4-6 domain |
| 9-15 domain engineers | Dedicated platform sub-team | 1 platform : 3-5 domain |
| 15+ domain engineers | Full platform team | Dedicated platform team |

---

## Anti-Patterns

| Anti-Pattern | Why It's Bad | Better Approach |
|--------------|-------------|-----------------|
| Domain team owns everything | No reuse, inconsistent quality | Platform provides shared services |
| Platform team owns everything | Slow, disconnected from business | Domain owns business logic |
| No clear ownership ("everyone owns it") | Nothing gets done | Explicit RACI per activity |
| Platform team as gatekeepers | Bottleneck, blocks domain velocity | Self-service with guardrails |
| No shared on-call | Incidents take too long to resolve | Joint on-call with clear escalation |
| Siloed evaluation | Platform measures technical, domain measures business, nobody sees the full picture | Shared dashboards, joint review |
