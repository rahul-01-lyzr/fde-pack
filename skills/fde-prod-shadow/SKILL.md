---
name: fde-prod-shadow
description: >-
  Executes Phase 3B (Steps 09-10): hardens MCP servers, runtime containers,
  least-privilege production entitlements, and telemetry, then plans and
  analyzes Production Shadow Mode where the agent runs on live cases alongside
  human operators without taking autonomous actions. Use when preparing
  production infrastructure for an agent, running shadow mode, grading live
  agent vs. human performance on an identical rubric, or converting shadow
  failures into golden regression cases.
---

# Phase 3B: Production Setup & Shadow Mode (Steps 09–10)

Offline evals prove the agent works on **frozen historical snapshots**. They do *not* prove it survives live integrations, stale schemas, rate limits, auth tokens, weird production edge cases, or real operational timing.

That is why Phase 3 finishes with two non-negotiable steps:
- **Step 09:** Harden the real production environment (MCP servers, least-privilege entitlements, triggers, security controls, observability).
- **Step 10:** Run **Production Shadow Mode**—executing on live production cases in parallel with human workers **without taking external or state-mutating actions**—and grading both human and agent on the exact same rubric.

## Prerequisites
Verify `fde-docs/06-hillclimbing-log.md` confirms the offline `holdout` split cleared Step 05 acceptance criteria with **zero Tier-0 critical errors**.

## Workflow

### Step 09: Production Environment Setup & Hardening
Audit and complete `fde-docs/07-prod-readiness.md` using [prod-readiness-checklist.md](./references/prod-readiness-checklist.md):
1. **Replace mocks with hardened production MCP servers / integrations:** Enforce strict timeouts, retries with backoff, circuit breakers, and explicit schema validation.
2. **Enforce Shadow-Mode Write Lock in Code (Not Prompts):** Physically disable or redirect all state-mutating / external-facing write tools to an immutable shadow sink. Never rely on a prompt saying "do not send emails yet."
3. **Lock down security & entitlements:** Apply least-privilege service credentials, approved ZDR model endpoints, PII redaction in logs, secret management, and network egress allowlists.
4. **Verify live triggers & telemetry:** Confirm event ingestion handles duplicate triggers idempotently, and every live shadow run emits complete structured traces (`trace_id`, `case_id`, `bundle_version`, tool calls, latency, token cost, proposed output).

### Step 10: Execute & Analyze Production Shadow Mode
Create the shadow plan and live report in `fde-docs/08-shadow-mode-report.md` using [shadow-mode-plan-template.md](./references/shadow-mode-plan-template.md):
1. **Define the shadow window & sample size** directly from `fde-docs/04-acceptance-criteria.md` (e.g., 2–4 weeks or N >= 100–200 live cases covering normal weekly/month-end cycles).
2. **Run blind / side-by-side SME grading on the IDENTICAL rubric:**
   - Capture both the **human operator's actual decision** and the **agent's shadow output** for the same live cases.
   - Have SMEs grade both using the exact Step 07 rubric (blinded where practical to remove bias).
   - **Important insight:** Side-by-side grading routinely discovers cases where the *human* made an error and the *agent* followed policy—quantify human baseline accuracy alongside agent accuracy!
3. **Classify every human-agent discrepancy:**
   - `Agent Wrong (Tier-0 / Tier-1 / Tier-2)` -> Root-cause from live trace.
   - `Human Wrong / Policy Drift` -> Document as business value / human QA calibration finding.
   - `Ambiguous / Undocumented Policy` -> Clarify with SME/Compliance and update `02-agent-sop.md`.
   - `Integration / Infra Defect` -> Fix schema, latency, auth, or trigger bug in production plumbing.
4. **Close the Golden Dataset loop:** Every genuine agent failure or surprise edge case from shadow mode **MUST** be anonymized, frozen (with its real tool responses), and added permanently to the Golden Dataset `regression` suite, fixed, and re-verified before closing shadow mode.
5. **Compute exit readiness:** Compare final shadow-window metrics (after any mid-shadow fixes) directly against `fde-docs/04-acceptance-criteria.md`. Update `fde-docs/00-engagement-status.md`.

## Verification Checklist
- [ ] All write/external tools are disabled or routed to a shadow sink **in code/config**, verified by an explicit negative test.
- [ ] `fde-docs/07-prod-readiness.md` passes security, entitlement, resilience, and observability checks.
- [ ] Shadow mode ran on real live traffic meeting the Step 05 sample size, with both human and agent graded on the identical rubric.
- [ ] Every shadow-mode failure was frozen and added to the Golden Dataset regression suite.
- [ ] `fde-docs/08-shadow-mode-report.md` gives an unambiguous PASS / EXTEND SHADOW verdict backed by hard numbers.
