# Agent Platform & MCP Design Checklist (Step 04)

Use this checklist while designing the platform architecture alongside the first use case.

## 1. MCP & Tool Design
- [ ] **Read/Write Separation:** Read tools and state-mutating write tools live behind separate permissions or separate MCP servers so Shadow Mode (Step 10) cannot accidentally mutate production state.
- [ ] **Coarse-Grained, Task-Aligned Tools:** Tools return clean, bounded, relevant fields rather than dumping raw 500KB payloads into the model context.
- [ ] **Strict Input Validation & Typed Schemas:** Tool schemas validate IDs, enums, date formats, and ranges server-side (never rely solely on prompt compliance).
- [ ] **Deterministic Error Semantics:** Tool errors clearly distinguish retryable transient failures from permanent authorization/not-found errors.
- [ ] **No Secret Leakage:** Credentials live strictly in the MCP server/gateway, never inside prompts or model-visible tool outputs.

## 2. Runtime, Governance & Data Residency
- [ ] **Approved Model Endpoint:** Model provider, region, and zero-data-retention (ZDR) / non-training contractual terms are confirmed with Legal/Infosec.
- [ ] **PII / Sensitive Data Handling:** Rules for masking, tokenization, or redaction before logging/tracing are explicitly defined.
- [ ] **Sandbox & Network Egress:** Agent runtime has deny-by-default egress, allowing only approved model endpoints and MCP servers.
- [ ] **Per-Case Resource Caps:** Hard caps on wall-clock time, tool invocations, and token spend prevent runaway loops.

## 3. Observability & Reproducibility
- [ ] **Immutable Trace Storage:** Full execution trajectories (inputs, prompt/SOP version hash, tool calls, model version, output) are stored with retention matching regulatory requirements.
- [ ] **Version Pinning:** Prompt, SOP/skills, tool schemas, and model snapshot IDs are versioned together so any historical case can be replayed deterministically in evals.
- [ ] **Platform Reuse Check:** Gateway auth, tracing, MCP wrappers, and eval runner are structured cleanly so Agent #2 reuses them without rebuilding plumbing.
