# Incident Postmortem Template

> **Purpose:** Structured format for AI system incident analysis and prevention.  
> **Usage:** Complete within 48 hours of every P1/P2 incident. Store in incident management system.  
> **Version:** 1.0.0 | Last Updated: 2026-07-09

---

## Incident Metadata

| Field                  | Value                                      |
|------------------------|--------------------------------------------|
| Incident ID            | `INC-YYYY-NNN`                             |
| Severity               | `P1 / P2 / P3 / P4`                       |
| Status                 | `Active / Mitigated / Resolved / Closed`   |
| Incident Commander     | `<name>`                                   |
| AI Service Affected    | `<service_name>`                           |
| Model Version          | `<model_and_version>`                      |
| Prompt Contract ID     | `<PC-YYYY-NNN>`                            |
| Date Detected          | `YYYY-MM-DD HH:MM UTC`                     |
| Date Mitigated         | `YYYY-MM-DD HH:MM UTC`                     |
| Date Resolved          | `YYYY-MM-DD HH:MM UTC`                     |
| Total Duration         | `<X hours Y minutes>`                      |
| Time to Detection (TTD)| `<X hours Y minutes>`                      |
| Time to Mitigation (TTM)| `<X hours Y minutes>`                     |
| Report Author          | `<name>`                                   |
| Report Date            | `YYYY-MM-DD`                               |

---

## 1. Executive Summary

> *2-3 sentences describing what happened, the impact, and the resolution. Written for non-technical stakeholders.*

**Example:**
Between 14:30 and 16:45 UTC on 2026-06-15, the customer support AI assistant began generating hallucinated refund amounts for approximately 340 queries. The issue was caused by a retrieval configuration change that reduced context quality below the faithfulness threshold. The service was rolled back to the previous configuration, and affected customers were notified.

---

## 2. Root Cause Category

> *Select the primary root cause category. Most AI incidents fall into one of these.*

| Category                          | Selected | Description                                                  |
|-----------------------------------|----------|--------------------------------------------------------------|
| Retrieval Failure                 | [ ]      | Vector store returned irrelevant or no results               |
| Hallucination / Faithfulness      | [ ]      | Model generated information not grounded in context          |
| Prompt Regression                 | [ ]      | Prompt change caused unexpected behavior change              |
| Model Drift / Behavior Change     | [ ]      | Model provider changed behavior without notice               |
| Data Quality Issue                | [ ]      | Stale, corrupted, or poisoned source data                    |
| Tool / Function Calling Error     | [ ]      | Agent invoked wrong tool or with wrong parameters            |
| Injection / Security Breach       | [ ]      | Adversarial input bypassed safety controls                   |
| Infrastructure Failure            | [ ]      | Latency spike, OOM, service crash, networking                |
| Configuration Error               | [ ]      | Wrong environment variable, feature flag, or threshold        |
| Cost / Rate Limit                 | [ ]      | Budget exceeded, rate limiting caused degraded responses      |
| Third-Party API Failure           | [ ]      | Model provider or external tool API outage                   |
| Human Operational Error           | [ ]      | Manual misconfiguration or unauthorized change                |

**Primary Root Cause:** `__________________________________`

**Contributing Factors:**
1. `__________________________________`
2. `__________________________________`
3. `__________________________________`

---

## 3. Timeline

| Time (UTC)       | Event                                              | Actor         |
|------------------|----------------------------------------------------|---------------|
| YYYY-MM-DD HH:MM | <Triggering event or change>                       | <who/what>    |
| YYYY-MM-DD HH:MM | <First anomaly observed>                           | <who/what>    |
| YYYY-MM-DD HH:MM | <Detection — automated alert or human noticed>     | <who/what>    |
| YYYY-MM-DD HH:MM | <Investigation started>                            | <who/what>    |
| YYYY-MM-DD HH:MM | <Root cause identified>                            | <who/what>    |
| YYYY-MM-DD HH:MM | <Mitigation applied>                               | <who/what>    |
| YYYY-MM-DD HH:MM | <Service fully restored>                           | <who/what>    |
| YYYY-MM-DD HH:MM | <Postmortem completed>                             | <who/what>    |

---

## 4. Detection Gap Analysis

> *How did this incident slip through existing controls?*

| Detection Layer           | Expected Behavior                | Actual Behavior                  | Gap? |
|---------------------------|----------------------------------|----------------------------------|------|
| Golden Set Regression     | <should have caught>             | <what happened>                  | Y/N  |
| Automated Faithfulness    | <should have caught>             | <what happened>                  | Y/N  |
| Anomaly Detection / Alert | <should have caught>             | <what happened>                  | Y/N  |
| User Feedback Loop        | <should have caught>             | <what happened>                  | Y/N  |
| Manual QA / Spot Check    | <should have caught>             | <what happened>                  | Y/N  |
| Red-Team Suite            | <should have caught>             | <what happened>                  | Y/N  |
| Observability / Tracing   | <should have caught>             | <what happened>                  | Y/N  |

**Why was detection delayed?**

> *Describe the specific reason the incident was not caught earlier.*

---

## 5. Blast Radius

> *Quantify the full impact of the incident.*

### Affected Users / Queries

| Metric                            | Value         |
|-----------------------------------|---------------|
| Total queries affected            |               |
| Unique users affected             |               |
| Duration of impact                |               |
| % of total traffic affected       |               |

### Impact Categories

| Category              | Impact Assessment                                                  |
|-----------------------|--------------------------------------------------------------------|
| User Experience       | <e.g., Users received incorrect refund amounts>                    |
| Data Integrity        | <e.g., No data was corrupted / X records were affected>            |
| Security / Privacy    | <e.g., No PII exposed / X records of PII were leaked>              |
| Financial             | <e.g., Estimated $X in incorrect transactions / refunds>           |
| Regulatory / Compliance | <e.g., No regulatory impact / GDPR notification required>       |
| Reputation            | <e.g., No external visibility / X social media complaints>         |
| Downstream Systems    | <e.g., No downstream impact / X integrated services affected>      |

---

## 6. Rollback Details

| Field                         | Value                                      |
|-------------------------------|--------------------------------------------|
| Rollback Method               | `<prompt revert / config revert / code deploy / model switch / traffic redirect>` |
| Rollback Initiated At         | `YYYY-MM-DD HH:MM UTC`                    |
| Rollback Completed At         | `YYYY-MM-DD HH:MM UTC`                    |
| Total Rollback Time           | `<X minutes>`                              |
| Rollback Automated?           | `Yes / No`                                 |
| Manual Steps Required         | `<list any manual steps>`                  |
| Verification Method           | `<how rollback was confirmed>`             |

---

## 7. Business Impact Summary

> *Written for leadership. Focus on business outcomes, not technical details.*

| Impact Dimension       | Description                                                  | Estimated Cost |
|------------------------|--------------------------------------------------------------|----------------|
| Revenue Impact         | <lost revenue, incorrect charges, compensation>             | $              |
| Customer Impact        | <support tickets, churn risk, satisfaction score drop>       | $              |
| Operational Cost       | <engineer hours, incident response, war room>               | $              |
| Compliance / Legal     | <fines, audit findings, notification costs>                 | $              |
| **Total Estimated Cost** |                                                          | **$**          |

---

## 8. New Regression Test Case

> *Every incident must produce at least one new regression test case.*

| Field                    | Value                                      |
|--------------------------|--------------------------------------------|
| Test Case ID             | `REG-YYYY-NNN`                             |
| Test Name                | `<descriptive name>`                       |
| Category                 | `<faithfulness / retrieval / safety / tool / latency>` |
| Input                    | `<exact query that triggered the incident>`|
| Expected Output          | `<what the correct response should be>`    |
| Actual Output (Incident) | `<what was actually produced>`             |
| Golden Set               | `<which golden dataset this was added to>` |
| Added By                 | `<name>`                                   |
| Added Date               | `YYYY-MM-DD`                               |
| Automated in CI?         | `Yes / No`                                 |

---

## 9. Control Changes

> *What controls are being added, modified, or improved as a result of this incident?*

### Immediate Changes (Completed)

| # | Change Description                        | Owner       | Completed Date |
|---|-------------------------------------------|-------------|----------------|
| 1 | <e.g., Reverted retrieval config>         |             |                |
| 2 | <e.g., Added faithfulness monitoring>     |             |                |

### Short-Term Changes (Within 2 Weeks)

| # | Change Description                        | Owner       | Target Date    |
|---|-------------------------------------------|-------------|----------------|
| 1 | <e.g., Add retrieval quality gate in CI>  |             |                |
| 2 | <e.g., Implement automated rollback>      |             |                |

### Long-Term Changes (Within 1 Quarter)

| # | Change Description                                | Owner       | Target Date    |
|---|---------------------------------------------------|-------------|----------------|
| 1 | <e.g., Implement canary deployments for prompts>  |             |                |
| 2 | <eeg., Add real-time faithfulness scoring>         |             |                |

---

## 10. Lessons Learned

### What Went Well

1. ________________________________________________
2. ________________________________________________
3. ________________________________________________

### What Went Poorly

1. ________________________________________________
2. ________________________________________________
3. ________________________________________________

### Where We Got Lucky

1. ________________________________________________
2. ________________________________________________

---

## 11. Action Items

| ID    | Action Item                                      | Owner       | Priority | Due Date    | Status    |
|-------|--------------------------------------------------|-------------|----------|-------------|-----------|
| AI-01 | <specific, measurable action>                    |             | P1       |             | Open      |
| AI-02 | <specific, measurable action>                    |             | P1       |             | Open      |
| AI-03 | <specific, measurable action>                    |             | P2       |             | Open      |
| AI-04 | <specific, measurable action>                    |             | P2       |             | Open      |

---

## Sign-Off

| Role                | Name | Date | Reviewed |
|---------------------|------|------|----------|
| Incident Commander  |      |      |          |
| Service Owner       |      |      |          |
| Platform Lead       |      |      |          |
| Security Lead       |      |      |          |
| Product Owner       |      |      |          |

---

## Appendix

### A. Relevant Traces / Logs

> *Attach or link to relevant observability data: traces, log excerpts, metric dashboards.*

### B. User Reports

> *Attach or link to user complaints or feedback that contributed to detection.*

### C. Communication Log

> *Record of internal and external communications during the incident.*

| Time (UTC)       | Channel     | Audience        | Message Summary     |
|------------------|-------------|-----------------|---------------------|
|                  |             |                 |                     |
