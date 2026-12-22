# Production Shadow Mode Plan & Report (Phase 3B — Step 10)

- **Use Case:** <Name>
- **Shadow Window:** `<YYYY-MM-DD>` to `<YYYY-MM-DD>`
- **Pinned Agent Bundle:** `<prompt/sop/tool/model version>` *(note any mid-shadow version bumps)*
- **Shadow Lead (FDE):** <Name>
- **Lead SME Grader:** <Name>

---

## 1. Shadow Mode Setup
- **Live Traffic Scope:** <e.g., 100% of incoming v1-eligible cases, or X% sample>
- **Write Isolation Mechanism:** <Confirmed read-only credentials + shadow sink table/bucket>
- **Grading Protocol:** Both human outcome and shadow agent output graded using the identical rubric from `fde-docs/05-eval-spec.md` (blinded: Yes / No).
- **Target Sample Size (from `04-acceptance-criteria.md`):** N >= `<Target>`

## 2. Head-to-Head Results Summary (Final Validated Window)

| Metric | Acceptance Bar (Step 05) | Human Baseline (Live Window) | Shadow Agent (Live Window) | Status |
| :--- | :---: | :---: | :---: | :---: |
| Total Cases Processed | N >= `<Target>` | | | |
| SME-Graded Sample Size | N >= `<Graded>` | | | |
| Overall Decision Accuracy | >= `<X>%` | | | Pass / Fail |
| Tier-0 Critical Errors | **0%** | | | Pass / Fail |
| Tier-1 Major Errors | <= `<Y>%` | | | Pass / Fail |
| Citation / Grounding Accuracy | >= `<99%>` | | | Pass / Fail |
| Appropriate Escalation Recall | >= `<Z>%` | | | Pass / Fail |
| False Escalation Rate | <= `<W>%` | | | Pass / Fail |
| Latency (p50 / p95) | <= `<A>`s / `<B>`s | N/A | | Pass / Fail |
| Cost per Case | <= `$<C>` | `$<Baseline>` | | Pass / Fail |

## 3. Discrepancy Breakdown (Human vs. Agent)

| Discrepancy Category | Count | % of Graded | Key Findings & Action Taken |
| :--- | :---: | :---: | :--- |
| Full Agreement (Both Correct) | | | |
| Agent Wrong — Tier 0 (Catastrophic) | | | *Must be 0 in final window; list fix + guardrail* |
| Agent Wrong — Tier 1 / Tier 2 | | | |
| Human Wrong / Agent Correct | | | *Document policy compliance win* |
| Policy Ambiguity (Neither Clearly Wrong) | | | *Document SOP update* |
| Infra / Integration / Timeout Error | | | *Document platform fix* |

## 4. Golden Dataset Regression Additions
| Shadow Case ID | Failure Summary | Added to Golden Set Version? | Fixed in Bundle Version | Verified Pass? |
| :--- | :--- | :---: | :---: | :---: |
| | | Yes (`v1.x`) | | Yes |

## 5. Shadow Mode Exit Verdict
- **Verdict:** `READY FOR GO-LIVE SIGN-OFF (Phase 4)` | `EXTEND SHADOW MODE (Fixes Required)`
- **Remaining Risks / Conditions for Launch:** <List any scoped restrictions, e.g., exclude Case Type C in v1>
