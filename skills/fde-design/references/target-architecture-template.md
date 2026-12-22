# Target Workflow & Agent Architecture (Phase 2B — Steps 03–04)

- **Use Case:** <Name>
- **ARD Version:** <Version>
- **Architecture Owner:** <Name>
- **Last Updated:** <YYYY-MM-DD>

---

## 1. Current vs. Target Workflow Mapping (Step 03)

> Verify every current-state step from `fde-docs/02-ard.md` appears below so no operational or compliance control is silently dropped.

| # | Current-State Step | Target Owner (`Code` / `Agent` / `Human` / `Retired`) | Target Behavior & Controls | Exception / Escalation Path |
| :---: | :--- | :---: | :--- | :--- |
| 1 | | | | |
| 2 | | | | |

## 2. Deterministic vs. Agentic Boundary Split

### Handled by Deterministic Code (Never Delegated to LLM)
- Input schema validation & normalization
- Authentication, authorization, and entitlement enforcement
- Financial / numeric calculations & threshold checks
- Idempotency keys, deduplication, and state-machine transitions
- Output schema validation, PII redaction, and hard policy blocks

### Handled by the Agent Loop
- Unstructured document/message interpretation
- Multi-source evidence synthesis & policy reasoning
- Dynamic read-only tool selection & cross-checking
- Drafting structured recommendations with source citations

### Handled by Human-in-the-Loop (HITL)
- Review/approval of irreversible or high-value actions
- Resolution of `ESCALATE` / `NEEDS_INFO` cases
- Ongoing QA sampling and policy edge-case adjudication

## 3. Agent Topology & Orchestration Pattern
- **Chosen Pattern:** `Single Bounded Agent` | `Deterministic Pipeline + Agent Step(s)` | `Orchestrator + Specialized Subagents`
- **Why this is the simplest sufficient pattern:** <Rationale>
- **Trigger:** <Event / Queue / API / Schedule>
- **Context & Memory Strategy:** <Per-case stateless vs. session store; max context budget; compaction/tool-result truncation>
- **Loop Safeguards:** Max turns = `<N>`, max tool calls = `<M>`, timeout = `<T>s`, max token/cost ceiling = `$<X>` per case.

```text
[Trigger] -> [Deterministic Pre-Flight] -> [Agent Loop + Read-Only MCP Tools]
          -> [Deterministic Policy/Schema Verifier]
          -> (Pass & Low Risk)  -> [Action / Draft Queue]
          -> (Escalate / High Risk / Fail) -> [HITL Review Queue]
```

## 4. Tool & MCP Server Contract (Step 04)

> Separate **Read** servers/tools from **Write** servers/tools so shadow mode can disable writes cleanly by configuration.

| MCP Server / Tool | Mode (`READ` / `WRITE`) | Backing System | Inputs -> Outputs | Entitlement Scope | Idempotent? |
| :--- | :---: | :--- | :--- | :--- | :---: |
| | READ | | | | N/A |
| | WRITE | | | | Yes / No |

## 5. Shared Agent Platform Architecture (Step 04)
- **Hosting & Data Residency:** <Managed cloud / VPC / On-prem; zero-data-retention (ZDR) model endpoint requirement>
- **Runtime Isolation:** <Container/sandbox boundaries, egress restrictions>
- **Observability & Audit Trail:** Every run logs `trace_id`, `case_id`, `prompt_version`, `sop_version`, `model_id`, ordered tool calls + redacted payloads, citations, final decision, latency, token/cost breakdown, and human override outcome.
- **Reusability Plan:** Which MCP servers, gateway middleware, eval runners, and telemetry schemas are shared for future agents in this business unit?
