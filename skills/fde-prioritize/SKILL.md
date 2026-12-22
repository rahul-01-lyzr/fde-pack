---
name: fde-prioritize
description: >-
  Triages and scores candidate AI agent use cases (Phase 1, Step 01) using a
  two-check framework (technical/commercial shape and operational readiness) to
  route ideas to Build, Backlog, Redirect, or Delay. Use when evaluating a new
  agent idea, prioritizing an enterprise AI backlog, or deciding whether a task
  truly needs an agent instead of deterministic code or standard ML.
---

# Phase 1: Prioritize the Use Case (Step 01)

Enterprises generate dozens of AI agent ideas, most of which should **not** be built as agents—either because simpler deterministic software solves them more reliably, or because the organization lacks the data access, SME bandwidth, or sponsor alignment to ship them.

Your job is to rigorously screen one or more candidate use cases and issue an unambiguous routing verdict: **Build Now**, **Backlog**, **Redirect**, or **Delay**.

## The Two Checks

### Check 1: Technical & Commercial Shape (Is it truly agent-shaped and worth building?)
Rule out simpler approaches first! Consult [agent-vs-alternatives-guide.md](./references/agent-vs-alternatives-guide.md) before recommending an agent.
An idea passes Check 1 only when:
- **Judgment over rigid rules:** The workflow requires interpreting messy context, policies, or unstructured inputs across multiple steps where branching logic cannot be cleanly hardcoded.
- **Tool / system orchestration:** Completing the task requires dynamically deciding which tools, queries, or records to consult next.
- **Verifiable outcomes:** A human SME can clearly grade whether an output is right or wrong.
- **Real commercial impact:** Volume x unit savings (or revenue/risk reduction) comfortably justifies build + eval + ongoing maintenance cost.
- **Acceptable error economics:** Mistakes can be caught by guardrails, verifiers, or human-in-the-loop (HITL) review before irreversible harm occurs.

### Check 2: Operational Readiness (Can this org actually ship it right now?)
Even a great agent-shaped idea stalls for months without operational prerequisites:
- **Named business sponsor** with authority to sign off go-live.
- **Dedicated SME capacity** (typically 2–4 hrs/week during discovery, eval calibration, and shadow mode).
- **Accessible systems & data** (API/DB/MCP path exists or can be provisioned within project timeline, plus historical cases for a frozen golden dataset).
- **Manageable compliance path** (Risk/Security/Legal stakeholders are identified and willing to align on acceptance criteria up front).
- **Clear operational home** (an engineering/ops team can own it after launch).

## Workflow

1. **Gather inputs** from the user or existing docs: problem statement, current manual workflow, rough volume/cost, systems touched, regulatory sensitivity, and stakeholder availability. Ask targeted questions only for missing deal-breaker inputs.
2. **Test the "No-Agent" alternative first:** Explicitly state whether deterministic code, a workflow script, traditional ML/classification, or a single structured LLM call could deliver 80%+ of the value at lower risk and cost.
3. **Score the 10-Question Fit Matrix** using [triage-scorecard-template.md](./references/triage-scorecard-template.md) (5 Shape/Value questions + 5 Readiness questions, each scored 0–2 with concrete evidence, not optimism).
4. **Assign a Routing Verdict**:
   - **Build Now:** Passes Check 1 (strong agent fit + clear ROI) AND passes Check 2 (data, SMEs, sponsor ready). Advance to `fde-discover`.
   - **Delay (Unblock First):** Passes Check 1, fails Check 2. List the exact prerequisite tickets (e.g., API access, SME allocation, data-residency approval) required to re-enter.
   - **Redirect:** Fails Check 1 technical shape because deterministic code, RPA, traditional ML, or a single-shot prompt is better suited. Specify the recommended non-agent architecture.
   - **Backlog / Reject:** Low commercial value, unverifiable output, or unacceptable unmitigable risk.
5. **Write the scorecard** to `fde-docs/01-triage-scorecard.md` (or a portfolio comparison table if triaging multiple candidates) and update `fde-docs/00-engagement-status.md`.

## Verification Checklist
- [ ] Explicitly evaluated non-agent alternatives (code, single LLM call, ML) before recommending an agent.
- [ ] Every score in the 10-question matrix cites concrete evidence or marks an explicit `UNKNOWN (verify before build)`.
- [ ] Long-lead operational blockers (data access, SME time, security/compliance) are surfaced with owners.
- [ ] Verdict is one of **Build Now**, **Delay**, **Redirect**, or **Backlog** with clear next steps.
