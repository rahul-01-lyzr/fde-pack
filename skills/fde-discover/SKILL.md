---
name: fde-discover
description: >-
  Runs Phase 2 discovery (Step 02: Learn the Work) for an AI agent engagement:
  prepares SME shadowing interviews, extracts actual vs. documented workflows
  from transcripts or SOPs, captures baseline operational metrics, drafts an
  explicit machine-executable Agent SOP, and initializes the living Agent
  Requirements Document (ARD). Use when starting discovery, analyzing SME notes
  or recordings, documenting current-state workflows, or writing an ARD/Agent SOP.
---

# Phase 2A: Discover the Use Case — Learn the Work (Step 02)

In real enterprises, **how work is actually done rarely matches the official handbook**. The real Standard Operating Procedure (SOP) lives in the heads of frontline Subject Matter Experts (SMEs): tacit workarounds, informal Slack escalations, spreadsheet lookups, and unwritten judgment calls.

Your goal is to surface that ground truth, establish quantitative baseline metrics, and produce two foundational artifacts:
1. `fde-docs/02-ard.md` — The living **Agent Requirements Document (ARD)** updated throughout the entire engagement.
2. `fde-docs/02-agent-sop.md` — An explicit, unambiguous **Agent SOP** (unlike human SOPs, an agent cannot rely on unwritten common sense).

## Workflow

### 1. Prepare or Analyze SME Discovery Sessions
- **If discovery has not happened yet:** Generate a tailored SME shadowing & interview plan using [sme-interview-guide.md](./references/sme-interview-guide.md). Emphasize watching SMEs walk through **3–5 real recent cases live** (including at least 1 messy/exception case), not just asking abstract questions.
- **If raw discovery inputs exist** (meeting transcripts, human SOPs, tickets, call logs, email threads, existing code): Read all available material carefully and extract:
  - Step-by-step actual workflow (triggers, inputs, systems queried, decisions, outputs).
  - **SOP vs. Reality deltas** (every place where operators deviate from written policy).
  - **Tacit judgment rules** ("how do you know when to escalate or reject?").
  - **Edge cases & failure modes** (the weird 15% of cases that consume 60% of SME time).

### 2. Capture Quantitative Baseline Metrics
Without a baseline, you cannot prove value or calibrate shadow mode later. Capture (or explicitly flag as `TO MEASURE` with an owner):
- **Case volume:** daily / weekly / monthly volume and seasonality.
- **Case mix:** simple vs. complex / exception distribution.
- **Cycle time:** end-to-end elapsed time AND active human handle time (median + p90).
- **Current human accuracy / error / rework rate:** QA audit pass rate, escalation rate, defect rate.
- **Current unit cost:** approximate cost per case.

### 3. Draft the Living Agent Requirements Document (ARD)
Create `fde-docs/02-ard.md` from [ard-template.md](./references/ard-template.md). Populate Sections 1–5 now (Problem, Scope/Non-Goals, Current-State Workflow, Systems & Data Inventory, Baseline Metrics, Open Questions) and leave clean placeholders for Sections 6–8 (Target Architecture, Platform, Acceptance Criteria) to be completed in `fde-design`.

### 4. Translate Human Process into an Explicit Agent SOP
Create `fde-docs/02-agent-sop.md` from [agent-sop-template.md](./references/agent-sop-template.md). Enforce strict agent-readiness rules:
- Replace vague human phrases ("use good judgment", "check if it looks off") with explicit decision criteria or mandatory escalation rules.
- Label obligations using **`MUST`**, **`SHOULD`**, **`MUST NOT`**, and **`ESCALATE IF`**.
- Require **ground-truth verification checks** after every critical lookup or calculation.
- Define **hard stop conditions** (missing required data, conflicting sources, max retries, confidence ambiguity, irreversible actions).

### 5. Flag Operational Blockers Early
Update `fde-docs/00-engagement-status.md` with any newly discovered system-access needs, data-export requirements for the future Golden Dataset (Step 07), or policy ambiguities that require SME/Compliance resolution before `fde-design`.

## Verification Checklist
- [ ] Current-state workflow reflects real observed cases, explicitly calling out SOP-vs-reality gaps.
- [ ] Baseline metrics (volume, handle time, error/rework rate, cost) are recorded or assigned an owner to collect.
- [ ] `fde-docs/02-ard.md` clearly separates **In Scope** vs. **Explicitly Out of Scope (v1)**.
- [ ] `fde-docs/02-agent-sop.md` contains zero ambiguous "use judgment" rules without concrete criteria or escalation triggers.
- [ ] Every unresolved SME/policy question is logged with a named owner.
