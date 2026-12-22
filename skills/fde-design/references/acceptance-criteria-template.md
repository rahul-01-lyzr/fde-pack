# Formal Acceptance Criteria & Guardrails (Phase 2B — Step 05)

> **Rule:** Obtain written sign-off on this document from Business, Risk, Security, and Compliance **before** hill-climbing or production hardening. This eliminates the "moving acceptance bar" that stalls launches.

- **Use Case:** <Name>
- **Version:** 1.0 (Draft / Locked)
- **Target Launch Mode:** `Shadow Mode -> Scoped Pilot -> Full Production`
- **Date Locked:** <YYYY-MM-DD>

---

## 1. Accuracy & Evaluation Quality Bar

| Dimension | Offline Golden Set Target (Step 08) | Production Shadow Mode Target (Step 10) | Minimum Sample Size & Stratification |
| :--- | :--- | :--- | :--- |
| Overall Decision / Outcome Accuracy | e.g., >= 95% (or >= Human Baseline + X%) | >= Human Baseline on identical rubric | e.g., N >= 100 stratified (60% typical, 25% complex, 15% adversarial/edge) |
| Citation / Grounding Accuracy | e.g., >= 99% claims backed by retrieved sources | >= 99% | Same sample |
| Appropriate Escalation Recall | e.g., >= 98% of true escalation cases caught | >= 98% | All escalation cases in window |
| False Escalation Rate | e.g., <= 15% of straightforward cases | <= 15% | All routine cases in window |
| Latency (p50 / p95) | <= `<X>`s / <= `<Y>`s | <= `<X>`s / <= `<Y>`s | Full run |
| Cost per Case | <= `$<Z>` | <= `$<Z>` | Full run |

## 2. Tiered Critical Errors (Zero-Tolerance Short-List)

| Tier | Definition | Concrete Examples for This Use Case | Maximum Allowed Rate | Required Safeguard (Code / HITL) |
| :---: | :--- | :--- | :---: | :--- |
| **Tier 0 (Catastrophic)** | Regulatory breach, financial loss, PII leak, unauthorized commitment, fabricated policy/fact | 1. <Example><br>2. <Example> | **0%** (Hard Blocker) | Deterministic policy check + mandatory HITL / read-only enforcement |
| **Tier 1 (Major)** | Wrong final decision requiring rework or customer correction, missed mandatory escalation | 1. <Example><br>2. <Example> | <= `<X>%` | Eval gate + SME review |
| **Tier 2 (Minor)** | Formatting, tone, verbose phrasing, suboptimal but correct reasoning | 1. <Example> | <= `<Y>%` | Style rubric + continuous tuning |

## 3. Mandatory Human-in-the-Loop (HITL) Checkpoints
- **Launch HITL Posture:** <e.g., 100% human review on all external/write actions, or 100% review on high-risk segment + 20% random QA on low-risk>
- **Actions ALWAYS Requiring Human Approval (v1):**
  1. <Irreversible write / payout / external regulatory filing>
  2. <Cases above threshold $X>
- **Pre-Agreed Evidence Threshold to Reduce HITL Later (Step 12):**
  - <e.g., >= N consecutive live cases over M weeks with >= X% agreement and 0 Tier-0 errors>

## 4. System Entitlements, Security & Compliance Guardrails
- **Read Entitlements:** <Exact systems, tables, APIs, row/tenant filters>
- **Write Entitlements:** <None in Shadow Mode; exact draft/write endpoints and caps in Production>
- **Data Handling:** <PII redaction rules, ZDR model endpoint, retention window, audit log immutability>
- **Out-of-Scope Rejection Behavior:** <Exact safe fallback message/status when triggered on unsupported inputs>

## 5. Business Success Metrics (Tied to Step 02 Baseline)
- **Leading Metrics (Weeks 1–4):** Active handle time reduction, agent draft acceptance rate without major edits, escalation accuracy, operator adoption rate.
- **Lagging Metrics (Months 1–3):** Net cost per case, SLA compliance rate, QA defect rate vs. historical baseline, backlog clearance.

## 6. Stakeholder Sign-Off Table

| Role | Named Approver | Status | Date | Notes / Conditions |
| :--- | :--- | :---: | :---: | :--- |
| Business Sponsor | | Pending / Approved | | |
| Lead SME | | Pending / Approved | | |
| Technical / FDE Lead | | Pending / Approved | | |
| Information Security | | Pending / Approved | | |
| Risk / Legal / Compliance | | Pending / Approved | | |
