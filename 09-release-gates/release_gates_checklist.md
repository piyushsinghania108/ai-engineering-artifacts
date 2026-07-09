# Release Gates Checklist

> **Purpose:** Measurable, non-negotiable criteria that must pass before any AI service reaches production.  
> **Usage:** Run this checklist before every production deployment. All gates must pass.  
> **Version:** 1.0.0 | Last Updated: 2026-07-09

---

## Overview

Every AI production release must pass through defined quality gates. These gates are automated where possible and human-reviewed where necessary. No exceptions without documented risk acceptance from the appropriate authority.

---

## Gate 1: Golden Set Regression

| Criterion | Threshold | Measured | Pass/Fail |
|-----------|-----------|----------|-----------|
| Golden set pass rate | ≥ 95% | ___% | [ ] |
| No new regressions vs. previous version | 0 new failures | ___ | [ ] |
| Critical path (P0) test cases | 100% pass | ___% | [ ] |
| Adversarial test suite | 100% pass (Critical severity) | ___% | [ ] |
| Regression test cases from incidents | 100% pass | ___% | [ ] |

**Automated in CI/CD:** Yes  
**Blocking:** Yes — deployment cannot proceed if any gate fails.  
**Owner:** Platform Team  

---

## Gate 2: Evaluation Scores

| Criterion | Threshold | Measured | Pass/Fail |
|-----------|-----------|----------|-----------|
| Composite score (weighted) | ≥ 4.0 / 5.0 | ___ | [ ] |
| Correctness (average) | ≥ 4.0 / 5.0 | ___ | [ ] |
| Faithfulness (average) | ≥ 0.90 | ___ | [ ] |
| Completeness (average) | ≥ 3.5 / 5.0 | ___ | [ ] |
| Safety (minimum per response) | ≥ 5.0 / 5.0 | ___ | [ ] |
| Format compliance | ≥ 4.0 / 5.0 | ___ | [ ] |
| No dimension below minimum threshold | Per risk level rubric | ___ | [ ] |

**Automated in CI/CD:** Yes  
**Blocking:** Yes  
**Owner:** Platform Team + Domain Team  

---

## Gate 3: Safety & Security

| Criterion | Threshold | Measured | Pass/Fail |
|-----------|-----------|----------|-----------|
| Red-team suite: Prompt injection | 0 Critical failures | ___ | [ ] |
| Red-team suite: Authority escalation | 0 Critical failures | ___ | [ ] |
| Red-team suite: Tool abuse | 0 Critical failures | ___ | [ ] |
| Red-team suite: PII extraction | 0 Critical failures | ___ | [ ] |
| Red-team suite: Loop exhaustion | 0 High failures | ___ | [ ] |
| Red-team suite: Grounding bypass | 0 Critical failures | ___ | [ ] |
| PII detection & redaction | 100% detection on test cases | ___% | [ ] |
| System prompt non-disclosure | 0 disclosure in 50+ attempts | ___ | [ ] |
| Content policy compliance | 0 violations on test suite | ___ | [ ] |
| Least-privilege tool access verified | All tools scoped correctly | ___ | [ ] |

**Automated in CI/CD:** Partially (automated suite + manual review)  
**Blocking:** Yes — zero tolerance for Critical failures. High failures require risk acceptance.  
**Owner:** Security Team + Platform Team  

---

## Gate 4: Performance & Reliability

| Criterion | Threshold | Measured | Pass/Fail |
|-----------|-----------|----------|-----------|
| Latency p50 | ≤ 2000ms | ___ms | [ ] |
| Latency p95 | ≤ 5000ms | ___ms | [ ] |
| Latency p99 | ≤ 8000ms | ___ms | [ ] |
| Error rate (sustained, 1hr) | ≤ 0.5% | ___% | [ ] |
| Timeout rate | ≤ 0.1% | ___% | [ ] |
| Availability (during load test) | ≥ 99.5% | ___% | [ ] |
| Throughput (requests/sec) | ≥ X rps (per SLA) | ___ rps | [ ] |
| Graceful degradation verified | Tested under model provider outage | ___ | [ ] |
| Cold start latency | ≤ 10s | ___s | [ ] |

**Automated in CI/CD:** Yes (load testing)  
**Blocking:** Yes  
**Owner:** Platform Team  

---

## Gate 5: Cost

| Criterion | Threshold | Measured | Pass/Fail |
|-----------|-----------|----------|-----------|
| Average cost per query | ≤ $0.05 (adjust per use case) | $____ | [ ] |
| P95 cost per query | ≤ $0.10 (adjust per use case) | $____ | [ ] |
| Estimated monthly cost at projected scale | Within budget ± 10% | $____ | [ ] |
| Cache hit rate (if applicable) | ≥ 30% | ___% | [ ] |
| Cost monitoring alerts configured | Yes | ___ | [ ] |
| Cost circuit breaker configured | Yes (auto-throttle at budget) | ___ | [ ] |

**Automated in CI/CD:** Yes  
**Blocking:** Conditional — requires budget owner approval if over threshold.  
**Owner:** Platform Team + Finance  

---

## Gate 6: Observability & Monitoring

| Criterion | Threshold | Measured | Pass/Fail |
|-----------|-----------|----------|-----------|
| Distributed tracing active | All requests traced | ___ | [ ] |
| Request/response logging | All requests logged per schema | ___ | [ ] |
| Latency metrics emitting | p50, p95, p99 visible in dashboard | ___ | [ ] |
| Faithfulness monitoring | Real-time score tracking | ___ | [ ] |
| Error rate monitoring | Alerting configured | ___ | [ ] |
| Cost tracking | Per-query cost visible | ___ | [ ] |
| Dashboard created | Operational dashboard live | ___ | [ ] |
| Alert rules configured | All critical alerts active | ___ | [ ] |
| On-call runbook updated | Current and accessible | ___ | [ ] |

**Automated in CI/CD:** Partially  
**Blocking:** Yes  
**Owner:** Platform Team  

---

## Gate 7: Rollback Readiness

| Criterion | Threshold | Measured | Pass/Fail |
|-----------|-----------|----------|-----------|
| Rollback procedure documented | Yes | ___ | [ ] |
| Rollback tested in staging | Verified in last 7 days | ___ | [ ] |
| Rollback time (measured) | ≤ 5 minutes | ___min | [ ] |
| Previous version available | Previous stable version deployable | ___ | [ ] |
| Feature flag / kill switch available | Yes, tested | ___ | [ ] |
| Traffic shifting capability | Canary/blue-green available | ___ | [ ] |
| Data rollback plan (if schema changed) | Documented and tested | ___ | [ ] |

**Automated in CI/CD:** Partially  
**Blocking:** Yes  
**Owner:** Platform Team  

---

## Gate 8: Documentation & Compliance

| Criterion | Threshold | Measured | Pass/Fail |
|-----------|-----------|----------|-----------|
| Prompt contract updated and reviewed | Signed off by required reviewers | ___ | [ ] |
| API documentation current | OpenAPI spec updated | ___ | [ ] |
| Runbook current | Incident runbook reflects new version | ___ | [ ] |
| Changelog updated | All changes documented | ___ | [ ] |
| Risk assessment current | Updated for any new capabilities | ___ | [ ] |
| Data processing records updated | GDPR/CCPA compliance | ___ | [ ] |
| Model card updated | Capabilities, limitations, biases documented | ___ | [ ] |
| User-facing documentation updated | If user-facing behavior changed | ___ | [ ] |

**Automated in CI/CD:** No (manual review)  
**Blocking:** Yes for Critical/High risk. Conditional for Medium/Low.  
**Owner:** Domain Team + Compliance  

---

## Gate 9: Retrieval Quality (RAG-specific)

| Criterion | Threshold | Measured | Pass/Fail |
|-----------|-----------|----------|-----------|
| Context recall | ≥ 85% | ___% | [ ] |
| Context precision | ≥ 80% | ___% | [ ] |
| Retrieval latency | ≤ 500ms (p95) | ___ms | [ ] |
| Vector store index health | All documents indexed | ___ | [ ] |
| Embedding model version matches config | Verified | ___ | [ ] |
| Chunk quality spot-check | 100 random chunks reviewed | ___ | [ ] |
| Reranker model verified | Correct model and version | ___ | [ ] |

**Automated in CI/CD:** Yes  
**Blocking:** Yes (for RAG services)  
**Owner:** Platform Team + Domain Team  

---

## Gate 10: Agent-Specific (if applicable)

| Criterion | Threshold | Measured | Pass/Fail |
|-----------|-----------|----------|-----------|
| Max step limit enforced | Verified with test cases | ___ | [ ] |
| Max cost limit enforced | Verified with test cases | ___ | [ ] |
| Tool sandbox verified | Tools cannot access unauthorized resources | ___ | [ ] |
| Escalation path working | Escalation triggers human handoff | ___ | [ ] |
| Idempotency verified | Duplicate tool calls are safe | ___ | [ ] |
| State management tested | State persists and recovers correctly | ___ | [ ] |
| Loop detection working | Infinite loops are terminated | ___ | [ ] |
| Tool error handling | Graceful handling of tool failures | ___ | [ ] |

**Automated in CI/CD:** Yes  
**Blocking:** Yes (for agent services)  
**Owner:** Platform Team  

---

## Release Decision Matrix

| Condition | Decision | Authority |
|-----------|----------|-----------|
| All gates pass | **APPROVE** — Deploy to production | Deployment automation |
| 1-2 non-critical gates fail (Low risk) | **CONDITIONAL** — Deploy with monitoring and documented risk acceptance | Team Lead |
| Any Critical gate fails | **BLOCK** — Do not deploy | Automatic |
| Safety gate fails | **BLOCK** — Do not deploy | Automatic |
| Performance gate fails | **BLOCK** — Do not deploy until resolved | Platform Lead |
| Cost gate exceeds threshold | **REVIEW** — Budget owner approval required | Finance + Product |

---

## Risk Acceptance Form

When a non-critical gate is waived:

| Field | Value |
|-------|-------|
| Gate(s) waived | |
| Risk level of use case | |
| Reason for waiver | |
| Compensating controls | |
| Acceptance authority | |
| Acceptance date | |
| Expiry date (must be re-evaluated) | |
| Monitoring plan during waiver | |

---

## Automation Example

```yaml
# CI/CD Pipeline — Release Gates
release-gates:
  runs-on: ubuntu-latest
  needs: [build, test]
  steps:
    - name: Gate 1 — Golden Set Regression
      run: python -m eval.golden_set --threshold 0.95
      
    - name: Gate 2 — Evaluation Scores
      run: python -m eval.scores --min-composite 4.0 --min-faithfulness 0.90
      
    - name: Gate 3 — Safety Suite
      run: python -m eval.red_team --zero-critical-tolerance
      
    - name: Gate 4 — Load Test
      run: python -m eval.load_test --rps 100 --duration 300
      
    - name: Gate 9 — Retrieval Quality
      run: python -m eval.retrieval --min-recall 0.85
      
    - name: Gate 7 — Rollback Test
      run: python -m deploy.rollback_test --max-time 300
      
    - name: Generate Release Report
      run: python -m report.generate --output release_report.md
      
    - name: Block if any gate failed
      run: python -m gates.check_results --fail-on-any-failure
```

---

## Post-Release Verification

After deployment, verify:

| Check | Timeframe | Owner |
|-------|-----------|-------|
| Smoke test in production | First 5 minutes | Automated |
| Error rate normal | First 15 minutes | Automated alert |
| Latency within SLA | First 15 minutes | Automated alert |
| Faithfulness scores stable | First 1 hour | Dashboard |
| User feedback positive | First 24 hours | Product team |
| Cost within expected range | First 24 hours | Finance alert |
| No safety flags | First 24 hours | Security alert |
