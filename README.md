# FDE Agent Skills (`fde-pack`)

A portable, harness-agnostic suite of **7 Agent Skills** and **18 ready-to-use templates & checklists** implementing the end-to-end **5-phase, 13-step Forward Deployed Engineering (FDE) AI agent delivery playbook** inspired by Anthropic's field guide, [*How Anthropic's engineers turn ideas into AI agents*](https://claude.com/resources/articles/how-anthropics-engineers-turn-ideas-into-ai-agents).

Built to the open [Agent Skills (`agentskills.io`)](https://agentskills.io) standard (`SKILL.md` + `references/`), so the exact same skills work natively across **Claude Code, Cursor, Antigravity, OpenAI Codex, Gemini CLI, OpenCode**, and any other coding harness that discovers `SKILL.md` directories.

> **Want a single file you can paste or upload into *any* chatbot, LLM, or harness without installing skills?** Grab [**The Ultimate FDE Framework** (`THE_ULTIMATE_FDE_FRAMEWORK.md`)](./THE_ULTIMATE_FDE_FRAMEWORK.md) — a self-contained, concise ~170-line reference covering all 5 phases, 13 steps, checklists, gates, and copy-paste kickoff prompts.

---

## Table of Contents

- [Why This Suite Exists](#why-this-suite-exists)
- [End-to-End Lifecycle Overview](#end-to-end-lifecycle-overview)
- [At-a-Glance Skills Matrix](#at-a-glance-skills-matrix)
- [Detailed Overview of All 7 Skills](#detailed-overview-of-all-7-skills)
  - [1. `fde-playbook` — Lifecycle Orchestrator](#1-fde-playbook--lifecycle-orchestrator)
  - [2. `fde-prioritize` — Phase 1: Use-Case Triage (Step 01)](#2-fde-prioritize--phase-1-use-case-triage-step-01)
  - [3. `fde-discover` — Phase 2A: Learn the Work (Step 02)](#3-fde-discover--phase-2a-learn-the-work-step-02)
  - [4. `fde-design` — Phase 2B: Architecture, Platform & Criteria (Steps 03–05)](#4-fde-design--phase-2b-architecture-platform--criteria-steps-0305)
  - [5. `fde-build-eval` — Phase 3A: Prototype, Evals & Hill-Climbing (Steps 06–08)](#5-fde-build-eval--phase-3a-prototype-evals--hill-climbing-steps-0608)
  - [6. `fde-prod-shadow` — Phase 3B: Production Setup & Shadow Mode (Steps 09–10)](#6-fde-prod-shadow--phase-3b-production-setup--shadow-mode-steps-0910)
  - [7. `fde-golive-sustain` — Phases 4–5: Go-Live, Rollout & Sustain (Steps 11–13)](#7-fde-golive-sustain--phases-45-go-live-rollout--sustain-steps-1113)
- [Shared Engagement Dossier (`fde-docs/`)](#shared-engagement-dossier-fde-docs)
- [Repository Structure](#repository-structure)
- [Installation](#installation)
- [Validation & Customization](#validation--customization)
- [License](#license)

---

## Why This Suite Exists

Building a working AI agent prototype takes **days**. Getting it safely into enterprise production takes **months**—and the bottleneck is rarely the code or the model. Real delays come from:

- Building agents for tasks better solved with deterministic code or simple ML
- Discovering how work is *actually* done vs. outdated handbooks
- Shifting acceptance criteria during late-stage risk/compliance reviews
- Testing against synthetic happy-path prompts instead of frozen real production snapshots
- Launching without shadow-mode proof, a no-meeting rollback switch, or named post-launch owners

This suite codifies the operational discipline that solves those bottlenecks using **progressive disclosure**: each `SKILL.md` stays concise (52–67 lines) to protect your agent's context window, loading detailed templates from `references/` only when needed.

---

## End-to-End Lifecycle Overview

```mermaid
flowchart LR
    O["fde-playbook<br/>(Orchestrator & Gate Tracker)"] -. routes .-> P1
    O -. routes .-> P2A
    O -. routes .-> P2B
    O -. routes .-> P3A
    O -. routes .-> P3B
    O -. routes .-> P45

    P1["Phase 1: Prioritize<br/>fde-prioritize (Step 01)"] --> P2A["Phase 2A: Discover<br/>fde-discover (Step 02)"]
    P2A --> P2B["Phase 2B: Design<br/>fde-design (Steps 03-05)"]
    P2B --> P3A["Phase 3A: Build & Eval<br/>fde-build-eval (Steps 06-08)"]
    P3A --> P3B["Phase 3B: Prod & Shadow<br/>fde-prod-shadow (Steps 09-10)"]
    P3B --> P45["Phases 4-5: Go-Live & Sustain<br/>fde-golive-sustain (Steps 11-13)"]
```

---

## At-a-Glance Skills Matrix

| # | Skill | Phase & Steps | Core Purpose | Outputs Created in Target Repo | Included Refs |
| :-: | :--- | :--- | :--- | :--- | :-: |
| 1 | [`fde-playbook`](./skills/fde-playbook/SKILL.md) | **Orchestrator** (All) | Detects current phase, tracks non-code blockers, checks exit gates, routes to phase skills | `fde-docs/00-engagement-status.md` | 2 |
| 2 | [`fde-prioritize`](./skills/fde-prioritize/SKILL.md) | **Phase 1** (Step 01) | Two-check triage (Shape + Readiness), 10-question matrix -> Build / Delay / Redirect / Backlog | `fde-docs/01-triage-scorecard.md` | 2 |
| 3 | [`fde-discover`](./skills/fde-discover/SKILL.md) | **Phase 2A** (Step 02) | SME shadowing guide, SOP-vs-reality extraction, baseline metrics, living ARD & explicit Agent SOP | `fde-docs/02-ard.md`, `fde-docs/02-agent-sop.md` | 3 |
| 4 | [`fde-design`](./skills/fde-design/SKILL.md) | **Phase 2B** (Steps 03–05) | Current-vs-target workflow, deterministic/agentic split, MCP platform, written Acceptance Criteria | `fde-docs/03-target-architecture.md`, `fde-docs/04-acceptance-criteria.md` | 3 |
| 5 | [`fde-build-eval`](./skills/fde-build-eval/SKILL.md) | **Phase 3A** (Steps 06–08) | Day-0 prototype (4 primitives), frozen real-data Golden Dataset + calibrated rubric, hill-climbing loop | Prototype, `fde-docs/05-eval-spec.md`, `fde-docs/06-hillclimbing-log.md` | 3 |
| 6 | [`fde-prod-shadow`](./skills/fde-prod-shadow/SKILL.md) | **Phase 3B** (Steps 09–10) | Prod MCP/entitlement hardening (code write lock) + Shadow Mode with identical-rubric SME grading | `fde-docs/07-prod-readiness.md`, `fde-docs/08-shadow-mode-report.md` | 2 |
| 7 | [`fde-golive-sustain`](./skills/fde-golive-sustain/SKILL.md) | **Phases 4–5** (Steps 11–13) | Go-Live Evidence Package, scoped cutover + no-meeting rollback runbook, dual co-ownership & sustainment | `fde-docs/09-golive-evidence-package.md`, `fde-docs/10-rollout-runbook.md`, `fde-docs/11-sustain-plan.md` | 3 |

---

## Detailed Overview of All 7 Skills

Inspect any `SKILL.md` or reference template directly below before installing.

### 1. `fde-playbook` — Lifecycle Orchestrator
- **Skill file:** [`skills/fde-playbook/SKILL.md`](./skills/fde-playbook/SKILL.md)
- **When to use:** Starting a new AI agent engagement, auditing project readiness, checking which FDE lifecycle phase comes next, or coordinating work across multiple phases.
- **What it does:**
  - Inspects existing workspace files and `fde-docs/` artifacts to pinpoint your exact step (Steps 01–13).
  - Initializes and maintains `fde-docs/00-engagement-status.md` with owners, exit-gate sign-offs, and **long-lead operational blockers** (data access, SME calendar time, Infosec/Compliance queues).
  - Runs phase exit-gate checks before advancing and records explicit gate waivers if a team fast-tracks intentionally.
- **Included references:**
  - [`engagement-state-template.md`](./skills/fde-playbook/references/engagement-state-template.md) — Engagement tracker, gate status table, blocker tracker, and risk/waiver log.
  - [`lifecycle-map.md`](./skills/fde-playbook/references/lifecycle-map.md) — Complete 5-phase, 13-step map with mandatory exit gates.
- **Example prompt:** *"Use `fde-playbook` to inspect this repo, initialize `fde-docs/00-engagement-status.md`, and tell me what phase and blockers we need to tackle next."*

---

### 2. `fde-prioritize` — Phase 1: Use-Case Triage (Step 01)
- **Skill file:** [`skills/fde-prioritize/SKILL.md`](./skills/fde-prioritize/SKILL.md)
- **When to use:** Evaluating a new AI agent proposal, prioritizing an enterprise AI backlog, or deciding whether a task actually needs an agent instead of deterministic code or standard ML.
- **What it does:**
  - Forces a **Non-Agent Alternative Check** first (deterministic rules, SQL/scripts, traditional ML, or single LLM call) before recommending an agent loop.
  - Runs the **Two-Check / 10-Question Fit Matrix** (5 Technical & Commercial Shape criteria + 5 Operational Readiness criteria).
  - Issues an unambiguous verdict—**Build Now**, **Delay (Unblock First)**, **Redirect (Non-Agent)**, or **Backlog / Reject**—saved to `fde-docs/01-triage-scorecard.md`.
- **Included references:**
  - [`triage-scorecard-template.md`](./skills/fde-prioritize/references/triage-scorecard-template.md) — Evidence-backed 10-question scoring scorecard and prerequisite tracker.
  - [`agent-vs-alternatives-guide.md`](./skills/fde-prioritize/references/agent-vs-alternatives-guide.md) — Quick selection matrix and classic enterprise agent anti-patterns.
- **Example prompt:** *"Use `fde-prioritize` to run the two-check triage scorecard on our proposed invoice-exception resolution agent."*

---

### 3. `fde-discover` — Phase 2A: Learn the Work (Step 02)
- **Skill file:** [`skills/fde-discover/SKILL.md`](./skills/fde-discover/SKILL.md)
- **When to use:** Preparing SME shadowing interviews, extracting actual vs. documented workflows from transcripts/notes/SOPs, capturing baseline metrics, or writing an ARD and Agent SOP.
- **What it does:**
  - Surfaces **SOP-vs-reality gaps**, tacit judgment rules, and the messy 15% edge cases that consume SME time.
  - Captures quantitative **baseline metrics** (volume, case mix, active handle time, cycle time, current human error/rework rate, unit cost).
  - Initializes the living **Agent Requirements Document** (`fde-docs/02-ard.md`) with clear v1 scope vs. non-goals.
  - Translates human tribal procedures into an explicit, unambiguous **Agent SOP** (`fde-docs/02-agent-sop.md`) using `MUST` / `SHOULD` / `MUST NOT` / `ESCALATE IF`, ground-truth checks, and strict output schemas.
- **Included references:**
  - [`sme-interview-guide.md`](./skills/fde-discover/references/sme-interview-guide.md) — 15-question shadowing script built around live walkthroughs of 3–5 real cases.
  - [`ard-template.md`](./skills/fde-discover/references/ard-template.md) — Living Agent Requirements Document spanning Phases 2–5.
  - [`agent-sop-template.md`](./skills/fde-discover/references/agent-sop-template.md) — Machine-executable Agent SOP with hard stop conditions and JSON output contract.
- **Example prompt:** *"Use `fde-discover` on `notes/sme-shadowing-transcript.md` to create `fde-docs/02-ard.md` and `fde-docs/02-agent-sop.md`."*

---

### 4. `fde-design` — Phase 2B: Architecture, Platform & Criteria (Steps 03–05)
- **Skill file:** [`skills/fde-design/SKILL.md`](./skills/fde-design/SKILL.md)
- **When to use:** Designing target agent workflows, drawing deterministic vs. agentic boundaries, architecting reusable MCP tool gateways, or locking written acceptance criteria with risk/security/compliance before building.
- **What it does:**
  - **Step 03 (Target Workflow):** Side-by-side Current vs. Target mapping ensuring no operational/compliance step is dropped; moves math, schema validation, permissions, and idempotent writes to deterministic code while reserving LLM reasoning for ambiguity/synthesis.
  - **Step 04 (Agent Platform & MCP):** Co-designs the reusable MCP tool gateway (strictly separating **READ** and **WRITE** tools to make shadow mode safe), sandboxed runtime, observability, and data-residency posture.
  - **Step 05 (Written Acceptance Criteria):** Locks measurable accuracy targets, **Tier-0 zero-tolerance critical errors**, mandatory HITL checkpoints, least-privilege entitlements, and stakeholder sign-off lines *before* hardening (`fde-docs/04-acceptance-criteria.md`).
- **Included references:**
  - [`target-architecture-template.md`](./skills/fde-design/references/target-architecture-template.md) — Current-vs-target map, hybrid boundary split, topology, and MCP contract table.
  - [`platform-mcp-checklist.md`](./skills/fde-design/references/platform-mcp-checklist.md) — MCP design, ZDR/privacy governance, egress sandboxing, and trace reproducibility checks.
  - [`acceptance-criteria-template.md`](./skills/fde-design/references/acceptance-criteria-template.md) — Sign-off contract with tiered critical errors, HITL graduation rules, and approver matrix.
- **Example prompt:** *"Use `fde-design` with our ARD to create `fde-docs/03-target-architecture.md` and lock `fde-docs/04-acceptance-criteria.md`."*

---

### 5. `fde-build-eval` — Phase 3A: Prototype, Evals & Hill-Climbing (Steps 06–08)
- **Skill file:** [`skills/fde-build-eval/SKILL.md`](./skills/fde-build-eval/SKILL.md)
- **When to use:** Building a day-zero agent prototype, constructing frozen-data golden evaluation datasets and calibrated rubrics, diagnosing execution traces, or hill-climbing accuracy toward acceptance criteria.
- **What it does:**
  - **Step 06 (Day-Zero Prototype):** Builds fast from 4 decoupled primitives (System Prompt, Skills/Agent SOP, Tools/MCP, Domain Knowledge) to put in front of SMEs on real cases within days.
  - **Step 07 (Evals & Frozen Golden Dataset):** Creates stratified `dev`, `holdout`, and `regression` splits from **frozen snapshots of real production inputs and tool responses** (never purely synthetic) plus deterministic-first graders and SME-calibrated binary LLM-as-judge rubrics (`fde-docs/05-eval-spec.md`).
  - **Step 08 (Hill-Climbing Loop):** Inspects full execution traces, clusters root causes (SOP gap vs. tool/schema vs. retrieval vs. missing deterministic code vs. eval defect), fixes **Tier-0 errors** and highest-frequency clusters one lever at a time, and validates generalization on the blind `holdout` split (`fde-docs/06-hillclimbing-log.md`).
- **Included references:**
  - [`golden-dataset-schema.md`](./skills/fde-build-eval/references/golden-dataset-schema.md) — Versioned JSONL case schema with frozen tool fixtures, stratification rules, and PII hygiene.
  - [`eval-rubric-template.md`](./skills/fde-build-eval/references/eval-rubric-template.md) — Hybrid deterministic + anchored binary judge rubric and SME inter-rater calibration record.
  - [`hillclimbing-log-template.md`](./skills/fde-build-eval/references/hillclimbing-log-template.md) — Structured trace-driven iteration log tracking bundle versions, metrics, and regressions.
- **Example prompt:** *"Use `fde-build-eval` to set up our frozen golden dataset schema, rubric calibration spec, and hill-climbing log against `fde-docs/04-acceptance-criteria.md`."*

---

### 6. `fde-prod-shadow` — Phase 3B: Production Setup & Shadow Mode (Steps 09–10)
- **Skill file:** [`skills/fde-prod-shadow/SKILL.md`](./skills/fde-prod-shadow/SKILL.md)
- **When to use:** Hardening MCP servers and production runtime infrastructure, planning or analyzing Production Shadow Mode, grading live agent vs. human performance on an identical rubric, or folding shadow failures into regression datasets.
- **What it does:**
  - **Step 09 (Prod Hardening):** Hardens live MCP connectors, secrets, least-privilege entitlements, idempotent triggers, PII-redacted tracing, per-case cost/turn caps, and **code-enforced write locks** (`fde-docs/07-prod-readiness.md`).
  - **Step 10 (Production Shadow Mode):** Runs live alongside human operators without taking autonomous actions, grades both human and agent on the **exact same Step 07 rubric**, categorizes every discrepancy (including cases where the human erred and the agent followed policy), and freezes every agent failure into the permanent Golden Dataset regression suite (`fde-docs/08-shadow-mode-report.md`).
- **Included references:**
  - [`prod-readiness-checklist.md`](./skills/fde-prod-shadow/references/prod-readiness-checklist.md) — Write-isolation negative test, MCP resilience, security/ZDR, budgets, and alerting checklist.
  - [`shadow-mode-plan-template.md`](./skills/fde-prod-shadow/references/shadow-mode-plan-template.md) — Head-to-head human vs. shadow agent scorecard, discrepancy breakdown, and regression log.
- **Example prompt:** *"Use `fde-prod-shadow` to audit production readiness and prepare our shadow-mode evaluation report."*

---

### 7. `fde-golive-sustain` — Phases 4–5: Go-Live, Rollout & Sustain (Steps 11–13)
- **Skill file:** [`skills/fde-golive-sustain/SKILL.md`](./skills/fde-golive-sustain/SKILL.md)
- **When to use:** Compiling the Go-Live Evidence Package for formal business/risk/security/compliance sign-off, planning production cutover and instant rollback runbooks, training frontline operators, or setting up post-launch ownership and monitoring.
- **What it does:**
  - **Step 11 (Go-Live Sign-Off):** Compiles one executive-ready evidence packet uniting locked Step 05 bars, offline `holdout` metrics, live Shadow Mode results, Tier-0 audit, security sign-off, and rollback proof (`fde-docs/09-golive-evidence-package.md`).
  - **Step 12 (Controlled Rollout):** Defines cutover scope (slice / pilot / full), quantitative HITL step-down gates, in-flight case handling, a **pre-authorized no-meeting instant rollback switch**, and anti-automation-bias operator training (`fde-docs/10-rollout-runbook.md`).
  - **Step 13 (Maintain & Sustain):** Establishes **Dual Co-Ownership** (named Technical Owner + named SME Owner), mandates automated regression evals before any prompt/SOP/tool/model release, and sets weekly/monthly live QA, drift, and cost-per-case cadences (`fde-docs/11-sustain-plan.md`).
- **Included references:**
  - [`golive-evidence-package-template.md`](./skills/fde-golive-sustain/references/golive-evidence-package-template.md) — Executive evidence summary and formal multi-stakeholder sign-off table.
  - [`rollout-runbook-template.md`](./skills/fde-golive-sustain/references/rollout-runbook-template.md) — Phased ramp, HITL graduation table, in-flight cutover rules, <5-min rollback switch, and operator guide.
  - [`sustain-ops-cadence.md`](./skills/fde-golive-sustain/references/sustain-ops-cadence.md) — Dual co-ownership charter, staged release policy, monitoring cadence, and feedback-to-eval loop.
- **Example prompt:** *"Use `fde-golive-sustain` to compile `fde-docs/09-golive-evidence-package.md`, our rollback runbook, and our dual-owner sustainment plan."*

---

## Shared Engagement Dossier (`fde-docs/`)

Every skill reads from and writes to a standardized `fde-docs/` folder inside your target project repository. This keeps full engagement continuity across sessions, teammates, and even different coding harnesses:

```text
<your-agent-project>/fde-docs/
├── 00-engagement-status.md         # Live phase tracker, owners, blockers, gate waivers
├── 01-triage-scorecard.md          # Phase 1: Two-check / 10-question routing verdict
├── 02-ard.md                       # Phase 2A+: Living Agent Requirements Document
├── 02-agent-sop.md                 # Phase 2A+: Machine-executable Agent SOP
├── 03-target-architecture.md       # Phase 2B: Workflow split, topology & MCP contracts
├── 04-acceptance-criteria.md       # Phase 2B: Written accuracy bar, Tier-0 errors & sign-offs
├── 05-eval-spec.md                 # Phase 3A: Frozen golden set schema & calibrated rubric
├── 06-hillclimbing-log.md          # Phase 3A: Trace-backed iteration history & holdout pass
├── 07-prod-readiness.md            # Phase 3B: Hardening, entitlements & write-lock verification
├── 08-shadow-mode-report.md        # Phase 3B: Live human vs. shadow agent head-to-head report
├── 09-golive-evidence-package.md   # Phase 4: Cumulative executive & risk/compliance sign-off
├── 10-rollout-runbook.md           # Phase 5A: Cutover plan, HITL thresholds & instant rollback
└── 11-sustain-plan.md              # Phase 5B: Dual co-owners, regression CI, drift & cost ops
```

---

## Repository Structure

```text
fde-pack/
├── README.md
├── THE_ULTIMATE_FDE_FRAMEWORK.md   # Standalone single-file framework for any LLM / chatbot / harness
├── LICENSE
├── .gitignore
├── scripts/
│   ├── install.sh                  # Cross-harness installer (symlink / copy / dry-run / uninstall)
│   └── validate_skills.py          # Automated agentskills.io & link validator
└── skills/
    ├── fde-playbook/               # Orchestrator (SKILL.md + 2 references)
    ├── fde-prioritize/             # Phase 1: Step 01 (SKILL.md + 2 references)
    ├── fde-discover/               # Phase 2A: Step 02 (SKILL.md + 3 references)
    ├── fde-design/                 # Phase 2B: Steps 03-05 (SKILL.md + 3 references)
    ├── fde-build-eval/             # Phase 3A: Steps 06-08 (SKILL.md + 3 references)
    ├── fde-prod-shadow/            # Phase 3B: Steps 09-10 (SKILL.md + 2 references)
    └── fde-golive-sustain/         # Phases 4-5: Steps 11-13 (SKILL.md + 3 references)
```

---

## Installation

### Option 1: Install via `install.sh` (Recommended — Supports Every Harness)

Clone this repository and run [`scripts/install.sh`](./scripts/install.sh) to symlink (default, stays synced with `git pull`) or copy all 7 skills:

```bash
git clone https://github.com/rahul-01-lyzr/fde-pack.git
cd fde-pack

# Preview what will be linked without touching any files
./scripts/install.sh --target all --dry-run

# Install to ALL major global harness paths at once:
#   ~/.agents/skills  (Antigravity, Codex, OpenCode)
#   ~/.claude/skills  (Claude Code)
#   ~/.cursor/skills  (Cursor)
#   ~/.gemini/skills  (Gemini CLI)
./scripts/install.sh --target all
```

Or install to a single harness or directly into a project repository:

```bash
# Single harness presets
./scripts/install.sh --target agents    # ~/.agents/skills (Antigravity, Codex, OpenCode)
./scripts/install.sh --target claude    # ~/.claude/skills (Claude Code)
./scripts/install.sh --target cursor    # ~/.cursor/skills (Cursor)
./scripts/install.sh --target gemini    # ~/.gemini/skills (Gemini CLI)
./scripts/install.sh --target codex     # ~/.codex/skills  (Legacy Codex direct path)

# Copy standalone into a client repository so your whole team shares them in Git
./scripts/install.sh --dir /path/to/client-repo/.agents/skills --mode copy

# Uninstall cleanly
./scripts/install.sh --target all --uninstall
```

### Option 2: Install Directly from GitHub with `npx skills`

Because this repository follows the standard `skills/<skill-name>/SKILL.md` layout, anyone using the open Skills CLI can install directly from your GitHub repo without cloning:

```bash
npx skills add rahul-01-lyzr/fde-pack
```

### Option 3: Selective / Manual Install

Each skill folder under `skills/` is completely self-contained. To install only specific phases, copy any individual folder (for example `skills/fde-discover`) into your harness's skills directory (`.agents/skills/`, `.claude/skills/`, `.cursor/skills/`, or `.gemini/skills/`).

> **Note:** Start a new chat/session in your coding harness after installing so it picks up the newly added skills.

---

## Validation & Customization

After editing or customizing any skill or reference template for your organization (e.g., adding company-specific compliance checklists), validate `agentskills.io` frontmatter compliance, naming rules, line budgets, and relative links:

```bash
python3 scripts/validate_skills.py
```

## License

MIT — see [LICENSE](./LICENSE).
