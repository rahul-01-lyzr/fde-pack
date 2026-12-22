# Agent vs. Simpler Alternatives Decision Guide

Always choose the **simplest architecture** that reliably solves the business problem. Agents add latency, non-determinism, token cost, and evaluation overhead—only pay that tax when the problem genuinely demands it.

## Quick Selection Matrix

| Signal | Recommended Approach | Why |
| :--- | :--- | :--- |
| Fixed schema, deterministic business rules, predictable inputs | **Traditional code / rules engine** | Cheaper, instant, 100% reproducible, trivial to unit-test. |
| High-volume structured prediction, scoring, or routing from tabular/text features | **Traditional ML / fine-tuned classifier** | Sub-100ms latency, predictable cost, well-understood calibration. |
| Single unstructured document -> summary, extraction, or classification with fixed steps | **Single LLM call or fixed workflow chain** | No open-ended loop needed; easier to eval and constrain. |
| Open-ended multi-step investigation, policy interpretation across messy systems, variable tool sequences, exception handling | **AI Agent (or Hybrid: deterministic backbone + bounded agent steps)** | Needs adaptive reasoning, dynamic tool selection, and iterative verification. |

## Hybrid Is Often Best
Even when a use case passes Check 1, **do not make the entire end-to-end process agentic**. In Phase 2 (`fde-design`), push deterministic validation, math, schema checks, permission enforcement, and idempotent writes into deterministic code—and confine the LLM agent strictly to steps requiring interpretation, synthesis, or judgment.

## Classic Anti-Patterns (Redirect or Reject)
- **"AI wrapper over a broken process":** Upstream data is garbage or systems have no APIs at all—fix data hygiene/integration first (`DELAY`).
- **"Zero-error tolerance with no human checkpoint and unverifiable output":** High liability without a feasible guardrail (`REJECT` or redesign with mandatory HITL).
- **"Demo bait":** Impressive on 3 cherry-picked examples, low case volume, no measurable business metric (`BACKLOG`).
- **"Deterministic disguised as agent":** An SOP with 12 rigid `if/else` rules over structured DB columns (`REDIRECT` to standard software).
