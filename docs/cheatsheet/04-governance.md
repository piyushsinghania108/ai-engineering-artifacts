# Section 4: Governance & Teams

> Sections 11–13 of the Elite AI Engineering Cheatsheet

[← Previous: Operations](03-operations.md) · [← Back to Table of Contents](README.md) · [Next: Artifacts & Quick Reference →](05-artifacts.md)

---

## 11. Failure Playbooks

| Failure | Detect | Recover | Prevent |
|---------|--------|---------|---------|
| **Hallucination** | Faithfulness drop | Force grounding | Reranker + citations |
| **Retrieval Miss** | Low confidence | HyDE + fallback | Hybrid retrieval |
| **Tool/Agent Failure** | Error rate | Backoff + escalation | Budgets + idempotency |
| **Latency/Cost** | Alerts | Smaller model + cache | Routing |
| **Prompt Injection** | Anomalous output | Block | XML boundaries |

> 📦 **Artifact:** 7 detailed failure playbooks → [`templates/failure-playbooks/PLAYBOOKS.md`](../../templates/failure-playbooks/PLAYBOOKS.md)  
> 📦 **Artifact:** Incident postmortem template → [`templates/postmortem/TEMPLATE.md`](../../templates/postmortem/TEMPLATE.md)

---

## 12. Security and Governance

### Controls

| Control | Description |
|---------|-------------|
| **Injection defense** | XML boundaries + system rules |
| **Least-privilege tools** | Tools scoped to minimum required permissions |
| **PII redaction** | Automatic detection and redaction of personal data |
| **Immutable logs** | Append-only audit trail for compliance |

> 📦 **Artifact:** Audit log schema → [`templates/audit-log/SCHEMA.md`](../../templates/audit-log/SCHEMA.md)  
> 📦 **Artifact:** Retention matrix → [`templates/retention-matrix/MATRIX.md`](../../templates/retention-matrix/MATRIX.md)  
> 📦 **Artifact:** PII redactor → [`security/pii_redactor.py`](../../security/pii_redactor.py)  
> 📦 **Artifact:** Compliance mapping → [`security/COMPLIANCE_MAPPING.md`](../../security/COMPLIANCE_MAPPING.md)

---

## 13. Team Operating Model

### Ownership

| Team | Owns |
|------|------|
| **Platform Team** | Infra, observability, evals, guardrails |
| **Domain Team** | Prompts, tools, business criteria |
| **Shared** | Model selection, incidents |

> 📦 **Artifact:** Full RACI matrix → [`templates/team-model/RACI.md`](../../templates/team-model/RACI.md)
