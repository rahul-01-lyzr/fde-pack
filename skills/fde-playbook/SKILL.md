---
name: fde-playbook
description: >-
  Orchestrates end-to-end Forward Deployed Engineering (FDE) AI agent delivery
  from use-case triage and discovery through architecture, evaluation, shadow
  mode, go-live, and production sustainment. Use when starting a new AI agent
  engagement, auditing project readiness, checking which FDE lifecycle phase is
  next, or coordinating work across multiple FDE phases.
---

# FDE Agent Delivery Playbook (Orchestrator)

Use this skill as the entry point for Forward Deployed Engineering (FDE) engagements that take an AI agent from an idea to safe, reliable enterprise production.

Based on the 5-phase, 13-step enterprise FDE methodology: **building a prototype takes days; getting it safely to production takes months**—and the bottleneck is almost never the model. Delays come from data access, subject-matter expert (SME) bandwidth, shifting acceptance bars, and risk/security/compliance sign-offs. This suite solves those bottlenecks systematically.

## Core Operating Rules

1. **Maintain a single engagement dossier** in `fde-docs/` at the project root so every phase hands off cleanly—even across different sessions or coding harnesses.
2. **Surface non-code critical-path blockers early**: data/API access, sandbox provisioning, SME calendar time, and compliance/security review lead times must be tracked from Phase 1 onward.
3. **Never skip written acceptance criteria (Step 05) before hardening** and **never skip frozen real-data evals (Step 07) or shadow mode (Step 10) before go-live** in regulated or high-stakes workflows.
4. **Keep the ARD (`fde-docs/02-ard.md`) as a living source of truth** updated across Phases 2–5.

## Lifecycle Routing Map

Inspect the workspace (especially `fde-docs/`) and route to the appropriate phase skill:

| Phase | Steps | Skill | Primary Output Artifact(s) |
| :--- | :--- | :--- | :--- |
| **1. Prioritize** | Step 01 | `fde-prioritize` | `fde-docs/01-triage-scorecard.md` |
| **2A. Discover** | Step 02 | `fde-discover` | `fde-docs/02-ard.md`, `fde-docs/02-agent-sop.md` |
| **2B. Design** | Steps 03–05 | `fde-design` | `fde-docs/03-target-architecture.md`, `fde-docs/04-acceptance-criteria.md` |
| **3A. Build & Eval** | Steps 06–08 | `fde-build-eval` | Day-0 prototype, `fde-docs/05-eval-spec.md`, frozen golden set, `fde-docs/06-hillclimbing-log.md` |
| **3B. Prod & Shadow** | Steps 09–10 | `fde-prod-shadow` | `fde-docs/07-prod-readiness.md`, `fde-docs/08-shadow-mode-report.md` |
| **4–5. Go-Live & Sustain** | Steps 11–13 | `fde-golive-sustain` | `fde-docs/09-golive-evidence-package.md`, `fde-docs/10-rollout-runbook.md`, `fde-docs/11-sustain-plan.md` |

For the full 13-step breakdown and phase exit gates, read [lifecycle-map.md](./references/lifecycle-map.md).

## Workflow

### 1. Assess Current Engagement State
1. Check whether `fde-docs/` exists in the workspace and inspect any existing artifacts (`00-engagement-status.md` through `11-sustain-plan.md`) plus relevant code, prompts, evals, or requirement docs.
2. If `fde-docs/00-engagement-status.md` does not exist, initialize it using [engagement-state-template.md](./references/engagement-state-template.md) after confirming the engagement name and goal with the user.
3. Identify:
   - Current phase and step (Steps 01–13).
   - Missing prerequisite gate artifacts (flag if the team jumped ahead—e.g., building prompts without locked acceptance criteria or real baseline data).
   - Active **long-lead operational blockers** (data access tickets, MCP/API credentials, SME availability, Infosec/Compliance review queues).

### 2. Run a Gate Check Before Advancing
Before moving to the next phase, verify the current phase's exit gate from [lifecycle-map.md](./references/lifecycle-map.md):
- If a gate is unmet, explicitly warn the user what risk they are taking (e.g., "moving acceptance bar", "synthetic eval blind spot", "unowned production drift") and offer to close the gap first.
- If the user wants to fast-track intentionally, record the accepted risk and waiver owner in `fde-docs/00-engagement-status.md`.

### 3. Hand Off to the Active Phase Skill
- Load and follow the matching phase skill (`fde-prioritize`, `fde-discover`, `fde-design`, `fde-build-eval`, `fde-prod-shadow`, or `fde-golive-sustain`).
- When a phase completes, update `fde-docs/00-engagement-status.md` with completed artifacts, open risks, and next-phase readiness.

## Verification Checklist
- [ ] `fde-docs/00-engagement-status.md` accurately reflects current phase, completed artifacts, owners, and non-code blockers.
- [ ] Every skipped gate or assumption has an explicit owner and mitigation recorded.
- [ ] The user knows the single highest-leverage next action (both engineering and organizational).
