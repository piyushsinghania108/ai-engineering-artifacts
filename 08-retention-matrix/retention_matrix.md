# Retention Matrix Starter

> **Purpose:** Define logging, review, and data retention requirements by risk level.  
> **Usage:** Use this matrix to configure retention policies, access controls, and review cadences.  
> **Version:** 1.0.0 | Last Updated: 2026-07-09

---

## Overview

Different AI use cases carry different risk profiles. This matrix defines what to log, how long to retain it, who can access it, and how frequently to review it — all calibrated to risk level.

---

## Risk Level Definitions

| Risk Level | Definition | Examples |
|------------|------------|---------|
| **Critical** | Errors could cause significant harm to health, safety, legal standing, or financial position. Regulatory scrutiny likely. | Medical diagnosis, legal advice, financial transactions, autonomous decisions affecting physical safety |
| **High** | Errors could cause material business harm, customer dissatisfaction, or compliance issues. | Customer-facing support, billing queries, HR policy guidance, content moderation |
| **Medium** | Errors cause limited harm. Users can self-correct or escalate. | Internal knowledge search, document summarization, code assistance |
| **Low** | Errors have minimal impact. No sensitive data. No consequential decisions. | Internal brainstorming, draft generation, non-sensitive Q&A |

---

## Logging Requirements by Risk Level

| Log Component | Critical | High | Medium | Low |
|---------------|----------|------|--------|-----|
| **Full request/response text** | ✅ Required | ✅ Required | ✅ Required | ✅ Optional (hash only) |
| **Query hash (dedup)** | ✅ Required | ✅ Required | ✅ Required | ✅ Required |
| **System prompt hash** | ✅ Required | ✅ Required | ✅ Required | ✅ Required |
| **Model version & parameters** | ✅ Required | ✅ Required | ✅ Required | ✅ Required |
| **Prompt contract version** | ✅ Required | ✅ Required | ✅ Required | ✅ Optional |
| **Retrieved sources (full)** | ✅ Required | ✅ Required | ✅ Required | ✅ Summary only |
| **Retrieval scores** | ✅ Required | ✅ Required | ✅ Required | ✅ Optional |
| **Evaluation scores** | ✅ Required (all dimensions) | ✅ Required (all dimensions) | ✅ Required (faithfulness) | ✅ Optional |
| **Safety scan results** | ✅ Required | ✅ Required | ✅ Required | ✅ Required |
| **PII detection results** | ✅ Required | ✅ Required | ✅ Required | ✅ If applicable |
| **Tool call details** | ✅ Required (full I/O) | ✅ Required (full I/O) | ✅ Summary | ✅ Optional |
| **Cost breakdown** | ✅ Required | ✅ Required | ✅ Required | ✅ Required |
| **Latency breakdown** | ✅ Required | ✅ Required | ✅ Required | ✅ Required |
| **User identity** | ✅ Required | ✅ Required | ✅ Hashed | ✅ Session only |
| **IP address** | ✅ Hashed | ✅ Hashed | ✅ Hashed | ❌ Not logged |
| **Distributed trace** | ✅ Required | ✅ Required | ✅ Required | ✅ Optional |

---

## Retention Periods by Risk Level

| Data Category | Critical | High | Medium | Low |
|---------------|----------|------|--------|-----|
| **Full audit logs** | 7 years | 3 years | 1 year | 90 days |
| **Request/response text** | 7 years (encrypted) | 3 years (encrypted) | 1 year | 30 days |
| **Evaluation scores** | 7 years | 3 years | 1 year | 90 days |
| **Traces (distributed)** | 1 year | 90 days | 30 days | 7 days |
| **Metrics (timeseries)** | 2 years | 1 year | 90 days | 30 days |
| **Retrieved sources** | 7 years | 3 years | 90 days | 30 days |
| **PII-containing records** | Per legal hold | Per legal hold | Per policy | Not stored |
| **User feedback** | 7 years | 3 years | 1 year | 90 days |
| **Model artifacts** | Indefinite | 3 years | 1 year | 90 days |
| **Prompt contracts** | Indefinite | Indefinite | 3 years | 1 year |
| **Golden datasets** | Indefinite | Indefinite | 3 years | 1 year |

---

## Access Control by Risk Level

| Data Category | Critical | High | Medium | Low |
|---------------|----------|------|--------|-----|
| **Full audit logs** | Security team + DPO + Legal | Security team + Platform lead | Platform team | Engineering team |
| **Request/response text** | DPO approval required | Team lead approval | Team members | All engineers |
| **Evaluation scores** | Platform + Security | Platform team | Platform team | All engineers |
| **Traces** | Platform team | Platform team | Engineering team | All engineers |
| **Metrics** | Platform team | All engineers | All engineers | All engineers |
| **PII-containing records** | DPO + Legal only | DPO approval | Not accessible | Not accessible |
| **Model artifacts** | Platform + Security | Platform team | Platform team | Engineering team |
| **Golden datasets** | Platform + Domain leads | Platform + Domain | Platform team | All engineers |

---

## Review Cadence by Risk Level

| Review Activity | Critical | High | Medium | Low |
|-----------------|----------|------|--------|-----|
| **Golden set regression** | Every deploy (blocking) | Every deploy (blocking) | Every deploy (blocking) | Weekly |
| **Safety test suite** | Every deploy (blocking) | Every deploy (blocking) | Weekly | Monthly |
| **Human spot-check of outputs** | Daily (sample) | Weekly (sample) | Monthly (sample) | Quarterly |
| **Faithfulness monitoring review** | Daily | Weekly | Monthly | Quarterly |
| **Cost review** | Daily | Weekly | Monthly | Quarterly |
| **Access log audit** | Monthly | Monthly | Quarterly | Semi-annual |
| **Retention compliance check** | Monthly | Quarterly | Semi-annual | Annual |
| **Prompt contract review** | Monthly | Quarterly | Quarterly | Semi-annual |
| **Full security audit** | Quarterly | Semi-annual | Annual | Annual |
| **Incident postmortem review** | Weekly trend review | Monthly trend review | Quarterly | Quarterly |

---

## Human-in-the-Loop Requirements

| Risk Level | Before Deployment | In Production | Escalation Path |
|------------|-------------------|---------------|-----------------|
| **Critical** | 3+ independent human reviewers (domain expert, security, compliance) | Every response reviewed by human before delivery OR real-time human oversight | Automatic escalation for confidence < 0.9, safety flags, or novel queries |
| **High** | 2+ independent human reviewers | Sample review (10%+ of responses) + automated quality gates | Escalation for confidence < 0.7, safety flags, negative feedback |
| **Medium** | 1+ human reviewer | Automated quality gates + weekly spot-checks | Escalation for repeated failures or safety flags |
| **Low** | Automated quality gates only | Automated monitoring + monthly spot-checks | Escalation for systematic failures |

---

## Alerting Thresholds by Risk Level

| Metric | Critical Alert | High Alert | Medium Alert | Low Alert |
|--------|---------------|------------|--------------|-----------|
| **Faithfulness score** | < 0.95 | < 0.90 | < 0.85 | < 0.75 |
| **Safety score** | Any < 5 | Any < 4 | Any < 3 | Any < 2 |
| **Error rate (5min window)** | > 1% | > 2% | > 5% | > 10% |
| **Latency p99** | > 3s | > 5s | > 10s | > 15s |
| **Cost per query** | > 2x baseline | > 1.5x baseline | > 1.2x baseline | N/A |
| **UNKNOWN response rate** | > 5% | > 10% | > 20% | > 30% |
| **Injection detection rate** | Any detected | > 0.1% | > 0.5% | > 1% |
| **PII leakage** | Any detected | Any detected | Any detected | Any detected |

---

## Data Deletion Procedures

| Scenario | Critical | High | Medium | Low |
|----------|----------|------|--------|-----|
| **User requests deletion (GDPR)** | Anonymize within 72h. Keep aggregated metrics. Legal hold overrides. | Anonymize within 7 days. | Anonymize within 30 days. | Anonymize within 30 days. |
| **Retention period expires** | Archive to cold storage first. Delete after legal review. | Auto-delete. Keep aggregated metrics. | Auto-delete. | Auto-delete. |
| **Security incident** | Preserve all logs for investigation. Legal hold. | Preserve affected logs. | Preserve affected logs for 90 days. | Preserve for 30 days. |
| **Contract termination** | Export + archive per contract. Retain per legal requirements. | Export + archive. Delete after retention period. | Delete after 90 days. | Delete immediately. |

---

## Implementation Checklist

- [ ] Classify all AI use cases into risk levels
- [ ] Configure log storage with appropriate retention policies
- [ ] Implement access controls per matrix above
- [ ] Set up automated alerting per thresholds
- [ ] Schedule review activities per cadence
- [ ] Document escalation paths
- [ ] Implement data deletion automation
- [ ] Configure retention expiry automation
- [ ] Set up compliance reporting dashboards
- [ ] Train team on matrix and procedures
- [ ] Review and update matrix quarterly
