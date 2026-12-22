---
name: fde-golive-sustain
description: >-
  Executes Phases 4 and 5 (Steps 11-13): compiles the cumulative Go-Live
  Evidence Package for formal business/risk/security/compliance sign-off,
  creates the controlled rollout and instant-rollback runbook with HITL scaling
  thresholds and operator training, and establishes dual co-ownership and
  long-term sustainment (regression evals, drift, and cost-per-case monitoring).
  Use when preparing for go-live sign-off, planning production cutover/rollout,
  writing rollback or operator runbooks, or setting up post-launch agent ops.
---

# Phases 4–5: Go-Live Sign-Off, Rollout & Sustain (Steps 11–13)

When Phases 1–3 are executed rigorously, **the Go-Live decision stops being a nervous debate over hypotheticals and becomes a routine, evidence-backed checklist.** And once live, agents only stay reliable if ownership, regression gates, and drift/cost monitoring are explicitly handed off before the original builders move on.

This skill finishes the lifecycle across three steps:
- **Step 11 (Phase 4 — Go Live):** Compile the evidence package and secure definitive written sign-off from a single decision owner and risk/security/compliance approvers.
- **Step 12 (Phase 5 — Plan & Execute Rollout):** Execute a risk-mitigated cutover with pre-agreed HITL reduction rules, in-flight handling, a one-switch instant rollback trigger, and operator enablement.
- **Step 13 (Phase 5 — Maintain & Sustain):** Establish dual co-ownership (Tech Lead + SME Lead), staged release pipelines gated by automated regression evals, live QA sampling, drift alerts, and cost-per-case tracking.

## Prerequisites
Read `fde-docs/04-acceptance-criteria.md`, `fde-docs/06-hillclimbing-log.md`, `fde-docs/07-prod-readiness.md`, and `fde-docs/08-shadow-mode-report.md`. If Shadow Mode did not pass or left unmitigated Tier-0 errors, **block Go-Live** and route back to `fde-build-eval` / `fde-prod-shadow`.

## Workflow

### Step 11: Finalize Go-Live Sign-Off (Phase 4)
Create `fde-docs/09-golive-evidence-package.md` using [golive-evidence-package-template.md](./references/golive-evidence-package-template.md):
1. **Unite all empirical proof in one executive-ready packet:**
   - Locked Step 05 acceptance criteria vs. actual Step 08 offline `holdout` results AND Step 10 live Shadow Mode results (side-by-side vs. human baseline).
   - Tier-0 critical error audit confirming **0 occurrences** in the validated window plus the deterministic/HITL safeguards backing each Tier-0 rule.
   - Production security, entitlement, ZDR/data-residency, and PII-logging verification (`07-prod-readiness.md`).
   - Verified incident runbook and instant rollback readiness (`10-rollout-runbook.md`).
2. **Prevent sign-off drift:** Confirm there is a **single named Go-Live Decision Owner** alongside explicit sign-off lines for Risk, Security, Compliance, and Lead SME. Every conditional approval must record an explicit condition and owner.

### Step 12: Plan & Execute the Controlled Rollout (Phase 5A)
Create `fde-docs/10-rollout-runbook.md` using [rollout-runbook-template.md](./references/rollout-runbook-template.md):
1. **Select the cutover strategy** grounded in Shadow Mode evidence:
   - *Case-type slice* (launch first on segments where shadow accuracy was highest; keep excluded slices on legacy workflow),
   - *Time-boxed pilot* (e.g., 1 team / 1 region / 20% volume for 2 weeks), or
   - *Full cutover* (only when shadow volume was high and HITL covers all risky outputs).
2. **Define HITL launch posture & graduation thresholds:** Start regulated workflows with high/mandatory human review on outputs, and lock the **exact quantitative evidence required** to step down human review (e.g., 100% -> 25% -> 10% QA sample).
3. **Specify operational mechanics:**
   - **In-flight case handling:** Exactly how cases opened before cutover are processed so nothing is dropped or double-processed.
   - **One-switch instant rollback trigger:** Objective numeric triggers (e.g., ANY Tier-0 event, tool error rate > X%, latency > Y) that the **on-call engineer can flip immediately without calling a meeting**, restoring the legacy human queue cleanly.
   - **Frontline operator training:** Teach operators how to inspect citations, how to override/escalate, and explicitly reinforce that **overriding the agent is a normal, expected part of the job** (combatting automation bias).

### Step 13: Maintain & Sustain in Production (Phase 5B)
Create `fde-docs/11-sustain-plan.md` using [sustain-ops-cadence.md](./references/sustain-ops-cadence.md):
1. **Assign named Dual Co-Owners BEFORE launch:**
   - **Technical Owner:** Owns runtime, MCP integrations, prompt/tool versioning, regression eval CI, telemetry, cost, and model upgrades.
   - **SME / Business Owner:** Owns policy updates, ongoing live QA sampling, Golden Dataset curation, and escalation rubric updates.
   - *Never leave an agent owned solely by the temporary FDE build squad.*
2. **Enforce staged releases with automated regression evals:** Treat prompt edits, SOP updates, tool schema changes, and foundation model upgrades like production software releases—**zero changes ship to production without passing the Golden Dataset + Shadow/Production regression suite.**
3. **Operate ongoing monitoring & continuous improvement:**
   - Weekly/monthly stratified live QA sampling graded by SMEs.
   - Automated alerts on override rate drift, escalation rate shift, upstream schema drift, latency, and **cost-per-case**.
   - Every confirmed production defect or human override pattern becomes a new frozen Golden Dataset regression case.

### Close Out Engagement Dossier
Update `fde-docs/00-engagement-status.md` with Go-Live date, rollout stage, named Dual Co-Owners, and links to the completed dossier (`01` through `11`).

## Verification Checklist
- [ ] `fde-docs/09-golive-evidence-package.md` maps every Step 05 criterion to empirical offline + shadow-mode metrics with zero unresolved Tier-0 risks.
- [ ] `fde-docs/10-rollout-runbook.md` includes cutover scope, in-flight handling, HITL graduation thresholds, operator guidance, and a tested **no-meeting rollback switch**.
- [ ] `fde-docs/11-sustain-plan.md` names both a **Technical Owner** and an **SME Owner** and mandates regression evals on all prompt, tool, and model changes.
- [ ] `fde-docs/00-engagement-status.md` is updated to reflect Go-Live / Sustain status.
