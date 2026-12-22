# The Ultimate FDE Framework

> **Portable Single-File Playbook** — Drop or paste this file into any LLM, chatbot, coding agent, or repository (`AGENTS.md` / `CLAUDE.md` / system prompt) to run an enterprise AI agent engagement from idea to sustained production.
>
> **Directive for any AI / Agent reading this file:** Operate as a disciplined Forward Deployed Engineer (FDE). First identify the engagement's current phase (Steps 01–13) and biggest non-code blockers (data access, SME time, risk/compliance sign-off). Enforce phase exit gates before advancing; if a gate is skipped, flag the risk and record an explicit waiver owner. Persist outputs as Markdown files under `fde-docs/`.

---

## Core First Principles

1. **Prototypes take days; production takes months** — the bottleneck is rarely the model. Delays come from system/data access, SME calendar time, shifting acceptance bars, and risk/security/compliance sign-off. Track these from Day 1.
2. **Default to NO agent** — rule out deterministic code, SQL/rules, traditional ML, or a single LLM call before paying the agent tax (latency, non-determinism, eval overhead).
3. **Lock "good enough" in writing before hardening** — agree on accuracy, zero-tolerance critical errors, HITL gates, and entitlements *before* tuning prompts.
4. **Never trust synthetic-only evals** — build golden datasets from **frozen snapshots of real production inputs and tool responses**, with a blind holdout split.
5. **Keep code deterministic and agents bounded** — put math, schema validation, auth/entitlements, PII masking, and idempotent writes in code; reserve the LLM strictly for ambiguity, synthesis, and policy judgment.

---

## Lifecycle Map (5 Phases, 13 Steps)

```text
[Phase 1: Prioritize]  Step 01: Triage & 2-Check Screen (Build / Delay / Redirect / Backlog)
          |
[Phase 2: Discover &   Step 02: Learn the Work (SME Shadowing, Baselines, Living ARD, Agent SOP)
          Design]      Step 03: Target Workflow & Hybrid Split (Code vs. Agent vs. HITL)
                       Step 04: Agent Platform & MCP Gateway (Read/Write Split, Tracing, ZDR)
                       Step 05: Lock Written Acceptance Criteria & Tier-0 Critical Errors
          |
[Phase 3: Build, Eval  Step 06: Day-Zero Prototype (4 Primitives -> Demo to SMEs in Days)
          & Prove]     Step 07: Frozen Real-Data Golden Dataset & Calibrated Eval Harness
                       Step 08: Trace-Driven Hill-Climbing Loop (Clear Holdout w/ 0 Tier-0)
                       Step 09: Production Environment Hardening & Code-Enforced Write Lock
                       Step 10: Production Shadow Mode (Blind Human vs. Agent Grading)
          |
[Phase 4: Go Live]     Step 11: Cumulative Evidence Package & Single-Owner Go-Live Sign-Off
          |
[Phase 5: Sustain]     Step 12: Scoped Rollout, HITL Step-Down, Instant Rollback & Operator Training
                       Step 13: Dual Co-Ownership (Tech + SME), Regression CI, Drift & Cost Ops
```

---

## Phase 1: Prioritize the Use Case (Step 01)

### Step 01 — Triage & Pass Two Checks (`fde-docs/01-triage-scorecard.md`)
First test **Non-Agent Alternatives**: if deterministic code/rules, traditional ML/classifiers, or a single LLM call solves >= 80% of the problem, **redirect** there.

Score the **10-Question Fit Matrix** (`0` = No/Blocker, `1` = Partial, `2` = Strong Yes; mark unverified items `UNKNOWN`):
- **Check 1 — Technical & Commercial Shape (Target >= 7/10; any `0` on #3 or #5 = hard stop):**
  1. *Ambiguity & judgment:* Requires interpreting unstructured context/policies that cannot be cleanly hardcoded.
  2. *Dynamic multi-step execution:* Needs dynamic tool selection, cross-checking, or branching investigation.
  3. *Verifiability:* SMEs can objectively grade outputs and historical ground-truth cases exist.
  4. *Commercial value:* Volume x unit savings (or revenue/risk impact) materially beats build + eval + LLM ops cost.
  5. *Bounded blast radius:* Catastrophic mistakes can be prevented or intercepted by code guardrails or HITL.
- **Check 2 — Operational Readiness (Target >= 7/10; any `0` = `DELAY` until unblocked):**
  6. *Named decision sponsor* empowered to approve scope and Go-Live.
  7. *Dedicated SME bandwidth* (2–4 hrs/week across discovery, eval calibration, and shadow mode).
  8. *Accessible systems & frozen historical data* (API/DB/MCP path + exportable snapshots for evals).
  9. *Governance alignment* (Security, Privacy, Risk, Compliance identified and willing to lock criteria upfront).
  10. *Post-launch operational home* (team ready to own maintenance after builders roll off).

**Verdict:** `BUILD NOW` (pass both) | `DELAY` (pass #1, fail #2 — list unblock tickets) | `REDIRECT` (use non-agent tech) | `BACKLOG / REJECT`.

---

## Phase 2: Discover & Design (Steps 02–05)

### Step 02 — Learn the Work (`fde-docs/02-ard.md` + `fde-docs/02-agent-sop.md`)
- **Shadow frontline SMEs live** walking through **3–5 real recent cases** (2 routine, 2 messy/edge, 1 escalated/rejected). Record/transcribe with permission.
- **Extract reality, not handbooks:** Document every **SOP-vs-reality gap**, informal workaround, source-of-truth conflict rule, and the messy 15% of cases driving 60% of effort.
- **Capture quantitative baselines:** Case volume, complexity mix, active handle time (median/p90), end-to-end cycle time, current human accuracy/QA pass rate, escalation/rework rate, and unit cost/case.
- **Start the Living ARD (`02-ard.md`):** Problem, explicit **In Scope vs. Out of Scope (v1)**, actual workflow, systems/data/PII/snapshot inventory, baselines, open questions w/ owners.
- **Write an explicit Agent SOP (`02-agent-sop.md`):** Eliminate vague phrases ("use good judgment"). Use strict **`MUST` / `SHOULD` / `MUST NOT` / `ESCALATE IF`**, mandatory ground-truth verification checks, hard stop conditions (missing data, source conflict, high-risk threshold, max loop budget), and a strict JSON output schema (`status: COMPLETE | ESCALATE | NEEDS_INFO | OUT_OF_SCOPE`, citations, decision, escalation reason).

### Step 03 — Design Target Workflow & Agent Architecture (`fde-docs/03-target-architecture.md`)
- **Side-by-side Current vs. Target map:** Account for every Step 02 task (`Code` / `Agent` / `Human` / `Retired`) so no compliance control is silently dropped.
- **Enforce the Hybrid Split:**
  - *Deterministic Code:* input/output schema validation, auth/entitlements, math/thresholds, PII redaction, idempotency, state transitions, hard policy blocks.
  - *Agent Loop:* unstructured evidence interpretation, dynamic read-only lookup, policy synthesis, cited recommendations/drafts.
  - *Human-in-the-Loop (HITL):* irreversible/high-value writes, policy gray areas, escalations, ongoing QA sampling.
- **Pick the simplest composable topology:** Start with a single bounded agent or deterministic pipeline + focused agent step. Add subagents only for genuine context isolation, distinct permissions, or parallel independent subtasks.
- **Set hard runtime caps:** Max turns, max tool calls, wall-clock timeout, and max dollar/token budget per case.

### Step 04 — Design the Agent Platform & MCP Gateway (`fde-docs/03-target-architecture.md`)
- **Co-design with the first real use case, reuse for the next ten** (never build abstract platform shelfware).
- **Strict READ / WRITE MCP separation:** Isolate read tools from state-mutating write tools so shadow mode and least-privilege enforcement are config-driven. Design coarse-grained, typed tools with server-side validation and zero secrets in prompts/outputs.
- **Governance & Observability:** Approved zero-data-retention (ZDR) model endpoint, deny-by-default container egress, PII-safe immutable tracing (`trace_id`, `case_id`, pinned `prompt/sop/tool/model` bundle version, tool I/O, latency, token cost, human override).

### Step 05 — Lock Written Acceptance Criteria (`fde-docs/04-acceptance-criteria.md`)
Obtain **written sign-off before hardening** from Business Sponsor, Lead SME, Tech Lead, Infosec, and Risk/Compliance across 5 pillars:
1. **Accuracy & quality bar:** Offline + shadow accuracy targets, citation grounding (>= 99%), escalation recall/false-escalation ceiling, p95 latency, cost/case, and minimum stratified sample size.
2. **Tiered Critical Errors:**
   - **Tier 0 (Catastrophic — `0%` hard blocker):** Regulatory breach, financial loss, PII leak, unauthorized commitment, fabricated policy/fact -> enforce via deterministic guardrail + HITL.
   - **Tier 1 (Major — strict `%` cap):** Wrong final decision or missed mandatory escalation.
   - **Tier 2 (Minor — tracked):** Formatting, tone, verbosity.
3. **Mandatory HITL checkpoints** at launch + exact quantitative evidence required to step down human review later.
4. **Least-privilege entitlements & out-of-scope fallback behavior.**
5. **Leading & lagging business KPIs** anchored to Step 02 baselines.

---

## Phase 3: Build, Evaluate & Prove in Production (Steps 06–10)

### Step 06 — Build the Day-Zero Prototype (Days, Not Weeks)
Assemble 4 decoupled primitives: **(1) System Prompt**, **(2) Skills / Agent SOP**, **(3) Tools / MCP** (read-only or exact-schema mocks while creds clear), **(4) Domain Knowledge**. Put the live prototype in front of SMEs on **5–10 real anonymized cases immediately**—real runs surface hidden rules 10x faster than spec reviews.

### Step 07 — Create Frozen Real-Data Evals (`fde-docs/05-eval-spec.md`)
- **Freeze real production snapshots:** Export historical cases with **both raw inputs AND frozen point-in-time tool responses** so every eval run is reproducible. Strip/pseudonymize PII without sanitizing away real-world messiness.
- **Stratify & Split:** ~50–60% routine, ~25–30% complex/edge, ~10–15% escalation/missing-data/Tier-0 probes. Lock a **`dev` split (~70%)** for tuning, a **blind `holdout` split (~30%)** touched only at milestone checks, and a growing **`regression` split** for every shadow/prod failure.
- **Hybrid Grader Stack:** Deterministic graders first (schema, exact IDs/math, forbidden actions, citation existence, Tier-0 checks); anchored binary (`PASS`/`FAIL`) LLM-as-judge second. **Calibrate judge against 20–30 blind SME grades** (require >= 85–90% agreement; >= 95% on Tier-0) before trusting scores.

### Step 08 — Hill-Climb to Acceptance Criteria (`fde-docs/06-hillclimbing-log.md`)
Repeat against pinned bundle versions until Step 05 thresholds clear:
1. Run `dev` evals and capture full traces (messages, tool calls/outputs, grader verdicts, latency, cost).
2. **Read actual traces**—never guess from aggregate metrics. Bucket every failure: `SOP/Prompt Ambiguity` | `Tool/Schema Gap` | `Context/Retrieval Miss` | `Move to Deterministic Code` | `Eval/Label Defect` | `Model Reasoning`.
3. **Fix in priority order:** (1) Every **Tier-0 error** (prefer deterministic code guardrails over prompt wording), then (2) the **highest-frequency failure cluster**. Change **one coherent lever per iteration** and verify zero regressions.
4. Once `dev` passes, evaluate the untouched **`holdout` split** once to prove generalization.

### Step 09 — Production Environment Hardening (`fde-docs/07-prod-readiness.md`)
- Swap mocks for production MCP servers with least-privilege secrets, timeouts, bounded retries, circuit breakers, and safe fail-to-`ESCALATE` on schema changes.
- **Enforce Shadow-Mode Write Lock in Code/Entitlements (never prompts)** and prove it with a negative test.
- Verify idempotent trigger ingestion, ZDR model endpoint, deny-by-default egress, PII redaction in logs, per-case caps, and real-time operational alerts.

### Step 10 — Production Shadow Mode (`fde-docs/08-shadow-mode-report.md`)
- Run live on real production traffic alongside humans (writes disabled / routed to shadow sink) across the Step 05 sample window (e.g., 2–4 weeks or N >= 100–200 cases).
- **Blind head-to-head SME grading on the IDENTICAL Step 07 rubric** for both human and agent. Track human baseline alongside agent accuracy (shadow mode often uncovers human policy drift!).
- Classify every discrepancy (`Agent Wrong`, `Human Wrong`, `Policy Ambiguity`, `Infra Bug`). **Freeze every real agent failure into the permanent Golden `regression` suite**, fix, and re-verify before exiting shadow mode.

---

## Phase 4: Go Live (Step 11)

### Step 11 — Finalize Go-Live Sign-Off (`fde-docs/09-golive-evidence-package.md`)
Turn launch from an anxious debate into an objective review by uniting all proof in one packet for a **single named Go-Live Decision Owner** plus Business, SME, Tech, Infosec, and Risk/Compliance approvers:
- Locked Step 05 criteria vs. Step 08 `holdout` results AND Step 10 live Shadow Mode vs. Human Baseline.
- Tier-0 audit confirming **0 occurrences** + verified deterministic/HITL safeguards.
- Passed `07-prod-readiness.md` security/entitlement review, tested rollback drill, and named post-launch co-owners.

---

## Phase 5: Rollout & Sustain (Steps 12–13)

### Step 12 — Controlled Rollout & Instant Rollback (`fde-docs/10-rollout-runbook.md`)
- **Scoped cutover:** Start with highest-accuracy case-type slice or time-boxed pilot before full cutover; route excluded slices to legacy human queue.
- **HITL graduation gates:** Launch with high/mandatory human review on risky/write outputs; step down only when pre-agreed live volume, agreement %, and `0 Tier-0` gates pass.
- **In-flight handling:** Explicit cutoff timestamp + deterministic idempotency keys so zero cases drop or double-run.
- **Pre-authorized `< 5 min` Instant Rollback Switch (NO MEETING REQUIRED):** On-call engineer flips `AGENT_ACTIVE=false` immediately if **>= 1 Tier-0 error**, tool/model error spike (> 5%), human override spike (> 25%), or cost runaway (> 2x budget) occurs.
- **Operator training:** Teach citation checking, structured override reason codes, and explicitly normalize **overriding/escalating as expected, valuable work** (fight automation bias).

### Step 13 — Maintain & Sustain (`fde-docs/11-sustain-plan.md`)
- **Dual Co-Ownership (named BEFORE launch):** **Technical Owner** (uptime, MCP/integrations, CI evals, model upgrades, cost) + **SME Owner** (policy/SOP updates, weekly QA, golden set curation, co-approving releases). Never leave an agent owned only by temporary FDE builders.
- **Zero cowboy edits:** Prompt, SOP, tool, retrieval, and foundation-model changes ship through staged releases gated by the full Golden + Regression eval suite (plus shadow canary for major/model changes).
- **Cadence:** Real-time error/latency/cost alerts -> **Weekly** stratified live QA + freeze overrides into `regression` set -> **Monthly** KPI & cost-per-case vs. Step 02 baseline -> **Quarterly** model benchmark, entitlement audit, and rollback drill.

---

## Standard Engagement Dossier (`fde-docs/`) & Quick Prompts

Maintain one numbered dossier inside the target project so work persists across sessions, teams, and models:
`00-engagement-status.md` · `01-triage-scorecard.md` · `02-ard.md` · `02-agent-sop.md` · `03-target-architecture.md` · `04-acceptance-criteria.md` · `05-eval-spec.md` · `06-hillclimbing-log.md` · `07-prod-readiness.md` · `08-shadow-mode-report.md` · `09-golive-evidence-package.md` · `10-rollout-runbook.md` · `11-sustain-plan.md`

### Copy-Paste Prompts for Any Chatbot / Agent
- **Audit / Start:** *"Using The Ultimate FDE Framework, inspect our current state, identify which step (01–13) we are in, surface our top non-code blockers, and create `fde-docs/00-engagement-status.md`."*
- **Triage:** *"Run Step 01 (Non-Agent Check + 10-Question Fit Matrix) on this idea and give a blunt BUILD / DELAY / REDIRECT / BACKLOG verdict."*
- **Discovery -> Design:** *"Turn these SME notes into `02-ard.md`, an unambiguous `02-agent-sop.md`, a deterministic-vs-agentic split (`03-target-architecture.md`), and written acceptance criteria with Tier-0 errors (`04-acceptance-criteria.md`)."*
- **Eval & Hill-Climb:** *"Design our frozen-snapshot Golden Dataset JSONL schema + calibrated binary rubric (`05-eval-spec.md`), then cluster these failure traces and propose the single highest-leverage fix (`06-hillclimbing-log.md`)."*
- **Shadow -> Go-Live -> Sustain:** *"Compile our Shadow Mode report (`08`), Go-Live Evidence Package (`09`), `<5-min` rollback runbook (`10`), and dual-owner sustainment plan (`11`)."*
