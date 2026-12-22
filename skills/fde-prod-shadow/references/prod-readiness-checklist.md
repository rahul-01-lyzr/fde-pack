# Production Environment Readiness Checklist (Phase 3B — Step 09)

- **Use Case:** <Name>
- **Environment:** `Production (Shadow Mode)` -> `Production (Active)`
- **Engineering Owner:** <Name>
- **Security Reviewer:** <Name>
- **Date:** <YYYY-MM-DD>

## 1. Shadow-Mode Safety & Write Isolation
- [ ] All state-mutating / external-facing write tools are disabled via hard config/entitlements (or routed to a read-only shadow sink)—**verified via negative test**.
- [ ] Agent service account holds **read-only** credentials in upstream systems of record during shadow mode.

## 2. MCP Servers & Live Integrations
- [ ] Every MCP server connects to live production endpoints with least-privilege scoped credentials stored in approved secrets manager.
- [ ] Per-tool timeouts, bounded retries, rate-limit handling, and circuit breakers are implemented and tested.
- [ ] Upstream schema changes or unexpected nulls fail safely to `ESCALATE` rather than silent corruption.
- [ ] Trigger ingestion is idempotent (duplicate webhook/queue delivery does not create duplicate runs or writes).

## 3. Security, Privacy & Model Governance
- [ ] Approved production model endpoint with zero-data-retention (ZDR) and data-residency compliance is configured.
- [ ] Runtime container/sandbox enforces deny-by-default network egress.
- [ ] PII/PCI/PHI masking/redaction is verified on logs, traces, and error alerts.
- [ ] Prompt-injection / untrusted-input boundaries are verified (untrusted content never elevates tool permissions).

## 4. Resilience, Budgets & Observability
- [ ] Hard per-case caps enforced in runtime: max turns, max tool calls, max wall-clock timeout, max token/dollar budget.
- [ ] Structured trace logging captures `trace_id`, `case_id`, `bundle_version`, tool latencies/errors, token usage, cost, and final output.
- [ ] Alerts configured for: error-rate spike, tool-outage spike, latency breach, cost-per-case spike, and silent trigger drought.
- [ ] On-call escalation path and basic operational runbook exist before shadow traffic starts.
