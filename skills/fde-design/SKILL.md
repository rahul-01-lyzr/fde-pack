---
name: fde-design
description: >-
  Executes Phase 2B design (Steps 03-05): designs the target agent workflow
  with explicit deterministic vs. agentic boundaries, architects the reusable
  agent platform and MCP tool gateway, and locks written acceptance criteria
  with tiered critical errors before building. Use when designing agent
  architecture, separating code from LLM reasoning, designing MCP/platform
  boundaries, or drafting formal acceptance criteria for risk and compliance sign-off.
---

# Phase 2B: Design Target Workflow, Platform & Acceptance Criteria (Steps 03–05)

Projects stall in late-stage UAT or compliance review for one predictable reason: **nobody locked down the architecture boundaries and definition of "good enough to launch" in writing before engineering started optimizing prompts.**

This skill completes Phase 2 by locking three interlocking designs:
- **Step 03:** Target-state workflow & agent architecture (what becomes code, what becomes agentic, what stays human).
- **Step 04:** Reusable agent platform & MCP tool gateway (co-designed with the first real use case, not in an ivory tower).
- **Step 05:** Formal written acceptance criteria & tiered critical errors signed off by Business, Risk, Security, and Compliance.

## Prerequisites
Read `fde-docs/02-ard.md` and `fde-docs/02-agent-sop.md` first. If discovery hasn't been completed, warn the user and run `fde-discover` (or record explicit assumptions).

## Workflow

### Step 03: Design the Target Workflow & Agent Architecture
Create `fde-docs/03-target-architecture.md` using [target-architecture-template.md](./references/target-architecture-template.md):
1. **Side-by-side Current vs. Target comparison:** Map every current-state step from `02-ard.md` to the target state in equal detail so SMEs can confirm **no compliance or operational step was silently dropped**.
2. **Apply Hybrid Task Grading (Deterministic vs. Agentic vs. Human):**
   - **Deterministic code:** schema validation, math/calculations, PII masking, entitlement checks, deduplication/idempotency, rigid `if/else` routing, database writes.
   - **Agentic LLM loop:** interpreting unstructured evidence, cross-referencing policies, synthesizing findings, deciding next read-only lookup, drafting recommendations/communications.
   - **Human-in-the-Loop (HITL):** irreversible writes, high-value/high-risk approvals, policy gray areas, escalations, and QA sampling.
3. **Choose the simplest composable agent pattern:** Prefer a single bounded agent loop or deterministic pipeline + focused agent step before introducing multi-agent / subagent orchestration. Only split into subagents when context isolation, distinct tool permissions, or parallel independent subtasks clearly demand it.
4. **Define triggers, state transitions, and failure/escalation paths** explicitly (including timeouts, tool outages, and unresolvable cases).

### Step 04: Design the Agent Platform & MCP Gateway
Populate the Platform section of `fde-docs/03-target-architecture.md` using [platform-mcp-checklist.md](./references/platform-mcp-checklist.md):
- **Co-design for the first use case, reuse for the next ten:** Anchor every platform component to real requirements from Step 03—avoid speculative abstractions.
- **MCP / Tool Gateway:** Group system-of-record integrations into clean, well-scoped MCP servers (separating **read-only tools** from **state-mutating write tools** so shadow mode and least-privilege enforcement are trivial).
- **Runtime, State & Observability:** Specify sandboxed execution, session/case state persistence, full trace capture (prompts, tool inputs/outputs, token usage, latency, model version), and hosting/data-residency posture.

### Step 05: Lock Written Acceptance Criteria (Before Hardening!)
Create `fde-docs/04-acceptance-criteria.md` using [acceptance-criteria-template.md](./references/acceptance-criteria-template.md). Every criterion must be **measurable, unambiguous, and pre-agreed with approvers**:
1. **Accuracy & quality thresholds** (including minimum evaluation sample size and stratification across easy/hard/edge cases).
2. **Tiered Critical Errors** (explicit short-list of **Tier 0 zero-tolerance catastrophic failures** vs. Tier 1 major and Tier 2 minor errors, plus deterministic guardrails where possible).
3. **Mandatory HITL checkpoints** (what requires human approval at launch, and what empirical evidence is needed later to relax review).
4. **System entitlements & guardrails** (exact read/write scopes, PII/data handling, rate/budget ceilings).
5. **Leading & lagging business metrics** tied directly back to the Step 02 baseline in `02-ard.md`.

### Finalize Phase 2 Handoff
- Update Sections 6–8 of the living ARD (`fde-docs/02-ard.md`) with concise summaries and links to `03-target-architecture.md` and `04-acceptance-criteria.md`.
- Update `fde-docs/00-engagement-status.md` with pending sign-offs on `04-acceptance-criteria.md`.

## Verification Checklist
- [ ] Every step from the Step 02 current-state workflow is accounted for in the target workflow (automated, agentic, human, or explicitly retired with approval).
- [ ] Deterministic code handles math, schema/policy hard checks, permissions, and idempotent writes—not the LLM.
- [ ] Read tools and write tools are cleanly separated at the MCP/tool boundary to enable safe shadow mode.
- [ ] `fde-docs/04-acceptance-criteria.md` defines concrete accuracy thresholds, a Tier-0 zero-tolerance critical error list, HITL gates, and named sign-off approvers.
