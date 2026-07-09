# Compliance Mapping

> **Purpose:** Map AI artifacts and controls to regulatory requirements (GDPR, SOC 2, HIPAA, EU AI Act).  
> **Version:** 1.0.0 | Last Updated: 2026-07-09

---

## Overview

This document maps each artifact and control in this collection to specific regulatory requirements. Use this for audit preparation, compliance reviews, and demonstrating due diligence.

---

## GDPR (General Data Protection Regulation)

| GDPR Article | Requirement | Relevant Artifact(s) | Control Implementation |
|-------------|-------------|---------------------|----------------------|
| Art. 5(1)(f) | Integrity and confidentiality | [Audit Log Schema](../07-audit-log/audit_log_schema.md), [Security Policy](../SECURITY.md) | Encryption at rest and in transit, immutable logs |
| Art. 5(2) | Accountability | [Audit Log Schema](../07-audit-log/audit_log_schema.md), [Retention Matrix](../08-retention-matrix/retention_matrix.md) | Full request traceability, retention policies |
| Art. 13-14 | Information provision | [Prompt Contract](../01-prompt-contract/prompt_contract_template.md) | Transparency in AI responses |
| Art. 17 | Right to erasure | [Retention Matrix](../08-retention-matrix/retention_matrix.md), [PII Redactor](../security/pii_redactor.py) | Data deletion procedures, PII redaction |
| Art. 22 | Automated decision-making | [Judge Rubric](../06-judge-rubric/judge_rubric_template.md), [Release Gates](../09-release-gates/release_gates_checklist.md) | Human review for high-risk decisions |
| Art. 25 | Data protection by design | [Security Policy](../SECURITY.md), [PII Redactor](../security/pii_redactor.py) | PII detection by default, least-privilege |
| Art. 30 | Records of processing | [Audit Log Schema](../07-audit-log/audit_log_schema.md) | 60+ field audit schema |
| Art. 32 | Security of processing | [Security Policy](../SECURITY.md), [Retention Matrix](../08-retention-matrix/retention_matrix.md) | Encryption, access controls, retention |
| Art. 35 | DPIA | [Release Gates](../09-release-gates/release_gates_checklist.md), [Failure Playbooks](../12-failure-playbooks/failure_playbooks.md) | Risk assessment, incident procedures |

---

## SOC 2 (Service Organization Control 2)

| SOC 2 Trust Service | Criteria | Relevant Artifact(s) | Control Implementation |
|---------------------|----------|---------------------|----------------------|
| CC6.1 | Logical access controls | [Retention Matrix](../08-retention-matrix/retention_matrix.md), [Team Model](../11-team-operating-model/team_operating_model.md) | Role-based access, least-privilege |
| CC6.2 | User authentication | [Production Skeleton](../04-production-skeleton/main.py) | Auth middleware, API key management |
| CC6.3 | User authorization | [Retention Matrix](../08-retention-matrix/retention_matrix.md) | Access control matrix by risk level |
| CC6.6 | Data disposal | [Retention Matrix](../08-retention-matrix/retention_matrix.md) | Retention periods, deletion procedures |
| CC7.1 | Vulnerability management | [Security Policy](../SECURITY.md), [CI/CD Pipeline](../.github/workflows/ci-cd.yml) | Dependency scanning, SAST, secret scanning |
| CC7.2 | Monitoring | [Observability Schema](../10-observability/observability_schema.md), [Alert Rules](../config/prometheus/alert_rules.yml) | Traces, metrics, events, alerting |
| CC7.3 | Incident response | [Incident Postmortem](../03-incident-postmortem/incident_postmortem_template.md), [Failure Playbooks](../12-failure-playbooks/failure_playbooks.md) | Structured incident procedures |
| CC7.4 | Recovery | [Failure Playbooks](../12-failure-playbooks/failure_playbooks.md), [Release Gates](../09-release-gates/release_gates_checklist.md) | Rollback procedures, recovery playbooks |
| CC8.1 | Change management | [Release Gates](../09-release-gates/release_gates_checklist.md), [CI/CD Pipeline](../.github/workflows/ci-cd.yml) | Automated gates, approval workflows |
| CC9.2 | Risk assessment | [Retention Matrix](../08-retention-matrix/retention_matrix.md), [Release Gates](../09-release-gates/release_gates_checklist.md) | Risk-level calibration, gate criteria |

---

## HIPAA (Health Insurance Portability and Accountability Act)

| HIPAA Rule | Requirement | Relevant Artifact(s) | Control Implementation |
|-----------|-------------|---------------------|----------------------|
| §164.312(a)(1) | Access control | [Retention Matrix](../08-retention-matrix/retention_matrix.md) | Role-based access, minimum necessary |
| §164.312(b) | Audit controls | [Audit Log Schema](../07-audit-log/audit_log_schema.md) | Immutable audit trail |
| §164.312(c)(1) | Integrity | [Audit Log Schema](../07-audit-log/audit_log_schema.md), [Observability](../10-observability/observability_schema.md) | Hash verification, immutable storage |
| §164.312(d) | Authentication | [Production Skeleton](../04-production-skeleton/main.py) | API authentication |
| §164.312(e)(1) | Transmission security | [Security Policy](../SECURITY.md) | TLS encryption |
| §164.308(a)(1) | Security management | [Security Policy](../SECURITY.md), [Release Gates](../09-release-gates/release_gates_checklist.md) | Risk analysis, security measures |
| §164.308(a)(5) | Security awareness | [Red-Team Prompts](../02-red-team-prompts/red_team_starter_prompts.md), [Failure Playbooks](../12-failure-playbooks/failure_playbooks.md) | Adversarial testing, incident training |
| §164.308(a)(6) | Incident response | [Incident Postmortem](../03-incident-postmortem/incident_postmortem_template.md) | Structured postmortem process |
| §164.502(b) | Minimum necessary | [PII Redactor](../security/pii_redactor.py), [Retention Matrix](../08-retention-matrix/retention_matrix.md) | PII redaction, access scoping |

---

## EU AI Act

| EU AI Act Article | Requirement | Relevant Artifact(s) | Control Implementation |
|-------------------|-------------|---------------------|----------------------|
| Art. 9 | Risk management system | [Release Gates](../09-release-gates/release_gates_checklist.md), [Retention Matrix](../08-retention-matrix/retention_matrix.md) | Risk levels, quality gates |
| Art. 10 | Data and data governance | [Golden Dataset](../05-golden-dataset/golden_dataset_template.md), [Audit Log](../07-audit-log/audit_log_schema.md) | Dataset quality, data lineage |
| Art. 11 | Technical documentation | [Prompt Contract](../01-prompt-contract/prompt_contract_template.md), [ARCHITECTURE.md](../ARCHITECTURE.md) | Version-controlled documentation |
| Art. 12 | Record-keeping | [Audit Log Schema](../07-audit-log/audit_log_schema.md) | 60+ field audit trail |
| Art. 13 | Transparency | [Prompt Contract](../01-prompt-contract/prompt_contract_template.md), [Judge Rubric](../06-judge-rubric/judge_rubric_template.md) | Output schema, confidence scores |
| Art. 14 | Human oversight | [Retention Matrix](../08-retention-matrix/retention_matrix.md), [Team Model](../11-team-operating-model/team_operating_model.md) | Human-in-the-loop by risk level |
| Art. 15 | Accuracy, robustness, cybersecurity | [Judge Rubric](../06-judge-rubric/judge_rubric_template.md), [Red-Team Prompts](../02-red-team-prompts/red_team_starter_prompts.md) | Evaluation rubric, adversarial testing |
| Art. 16 | Quality management | [Release Gates](../09-release-gates/release_gates_checklist.md) | Measurable quality gates |
| Art. 52 | Registration | [Audit Log Schema](../07-audit-log/audit_log_schema.md), [Prompt Contract](../01-prompt-contract/prompt_contract_template.md) | Model registration, version tracking |

---

## Quick Compliance Checklist

### Before Launch

- [ ] GDPR: PII detection and redaction implemented (`PII Redactor`)
- [ ] GDPR: Data retention policy defined (`Retention Matrix`)
- [ ] GDPR: Right to erasure procedure documented
- [ ] SOC 2: Audit logging enabled (`Audit Log Schema`)
- [ ] SOC 2: Access controls configured (`Retention Matrix`)
- [ ] SOC 2: Incident response plan documented (`Failure Playbooks`)
- [ ] HIPAA: PHI protection implemented (if applicable)
- [ ] EU AI Act: Risk assessment completed (`Release Gates`)
- [ ] EU AI Act: Technical documentation current (`Prompt Contract`)
- [ ] EU AI Act: Human oversight mechanism in place (`Team Model`)

### Ongoing

- [ ] Monthly: Review audit logs for anomalies
- [ ] Monthly: Update risk assessment
- [ ] Quarterly: Run full red-team suite
- [ ] Quarterly: Review and update compliance mapping
- [ ] Annually: Full compliance audit
