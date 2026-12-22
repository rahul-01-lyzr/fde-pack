# Production Rollout & Rollback Runbook (Phase 5A — Step 12)

- **Use Case:** <Name>
- **Launch Date:** <YYYY-MM-DD>
- **Rollout Commander (Tech):** <Name>
- **Operations Lead (SME):** <Name>

---

## 1. Cutover Strategy & Phased Ramp
- **Strategy:** `Case-Type Slice` | `Time-Boxed Pilot` | `Full Cutover`
- **Phase A (Weeks 1–2):** <e.g., Top 2 highest-accuracy case types, 100% HITL review before final action>
- **Phase B (Weeks 3–6):** <e.g., Expand to full v1 case types, step down HITL on low-risk cases if graduation gate met>
- **Explicit Exclusions:** <Case types routed straight to legacy human queue>

## 2. Pre-Agreed HITL Scaling Thresholds
| Stage | HITL Review Scope | Mandatory Evidence to Advance to Next Stage | Approver |
| :--- | :--- | :--- | :--- |
| Stage 1 (Launch) | 100% review on all actions | N >= `<200>` live cases, >= `<X>%` human agreement, **0 Tier-0 errors**, stable latency/cost | Tech + SME + Risk |
| Stage 2 (Scaled) | 100% high-risk + `<20%>` random QA sample on low-risk | N >= `<500>` live cases over 4 weeks, QA accuracy >= `<X>%`, **0 Tier-0 errors** | Tech + SME + Risk |
| Stage 3 (Steady State) | 100% irreversible/high-risk + `<5–10%>` continuous QA sample | Ongoing sustainment cadence (`11-sustain-plan.md`) | Dual Co-Owners |

## 3. In-Flight Case Handling at Cutover
- **Cutoff Timestamp:** `<YYYY-MM-DD HH:MM UTC>`
- **Cases opened BEFORE cutoff:** Remain exclusively on the legacy human workflow (agent trigger filter ignores `created_at < cutoff`).
- **Cases opened AFTER cutoff:** Routed through the agent pipeline according to Stage 1 scope rules.
- **Duplicate Prevention:** Idempotency key = `<case_id + workflow_version>` enforced in deterministic gateway.

## 4. Instant Rollback Trigger (NO MEETING REQUIRED)
The on-call engineer has pre-authorized authority to flip the kill switch immediately if **ANY** trigger fires:

| Trigger | Threshold | Immediate Action |
| :--- | :--- | :--- |
| Confirmed or suspected Tier-0 Critical Error | **>= 1 occurrence** | Flip feature flag `AGENT_ACTIVE=false` -> route all new cases to legacy queue -> page Tech & SME Owners |
| Tool / MCP / Model failure or timeout spike | > `<5%>` over 15 min | Pause agent intake -> route to legacy queue -> investigate upstream health |
| Human override / rejection rate spike | > `<25%>` over a single shift | Pause affected case slice -> inspect live traces with SME Owner |
| Cost-per-case or token runaway | > `<2x>` budget ceiling | Engage rate cap / circuit breaker -> fall back to legacy queue |

### Rollback Execution Steps (Target Time: < 5 Minutes)
1. Set `AGENT_ACTIVE=false` (or revert MCP write entitlements to read-only shadow mode).
2. Verify incoming queue routes cleanly to legacy human queue (`<dashboard_link>`).
3. Drain or reassign any in-flight agent-drafted cases to human review.
4. Post incident update in `<#ops-channel>` and open a postmortem + Golden Dataset regression ticket.

## 5. Frontline Operator Training & Enablement
- **How to review agent outputs:** Always verify source citations against linked system records before approving.
- **How to override / escalate:** Use `<Override / Escalate button>` and select a structured reason code (`Wrong Policy`, `Missing Data`, `Bad Tone`, `Risk/Compliance Concern`).
- **Cultural norm (anti-automation-bias):** Emphasize in training and team standups that **overriding or escalating away from the agent is normal, expected, and valuable feedback—never a failure**.
