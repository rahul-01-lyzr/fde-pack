# Agent Requirements Document (ARD): <Use Case Name>

> **Living Document:** Initiated in Phase 2A (`fde-discover`), expanded in Phase 2B (`fde-design`), and kept in sync through Go-Live and Sustain.

- **Version:** 0.1
- **Last Updated:** <YYYY-MM-DD>
- **FDE / Tech Lead:** <Name>
- **Business Sponsor:** <Name>
- **Lead SME:** <Name>
- **Risk / Compliance Approver(s):** <Names>

---

## 1. Problem Statement & Business Objective
- **What work is being done today and why is it painful?**
- **Target business outcome:** (e.g., reduce active handle time by X%, clear backlog SLA, improve consistency/auditability)

## 2. Scope & Explicit Non-Goals (v1)
### In Scope (v1)
- <Case types, channels, geographies, customer tiers>

### Explicitly Out of Scope (v1)
- <High-risk edge cases, unsupported channels, autonomous irreversible writes, etc.>

## 3. Current-State Workflow (As-Is Reality)
### Trigger & Inputs
- **Trigger:** <Event, ticket, email, webhook, schedule>
- **Input artifacts:** <Fields, attachments, unstructured text, upstream IDs>

### Step-by-Step Actual Execution
| Step | Actor | Action Performed | Systems / Data Read or Written | Tacit Rules & Workarounds | Known Pain / Failure Modes |
| :---: | :--- | :--- | :--- | :--- | :--- |
| 1 | | | | | |
| 2 | | | | | |

### SOP vs. Reality Gaps Discovered
- <Gap 1: Written SOP says X, SMEs actually do Y because Z>

## 4. Systems, Data & Access Inventory
| System / Source | Access Needed (Read/Write) | Auth / Protocol (API, DB, MCP, UI) | Data Sensitivity (PII/PCI/PHI/Confidential) | Historical Snapshot Available for Evals? | Access Ticket / Owner |
| :--- | :---: | :--- | :--- | :---: | :--- |
| | | | | Yes / No | |

## 5. Quantitative Baseline Metrics (As-Is)
| Metric | Current Baseline | Measurement Source / Period | Target (v1) |
| :--- | :--- | :--- | :--- |
| Case volume (per week/month) | | | |
| Case complexity mix (% simple / complex / exception) | | | |
| Active human handle time (median / p90) | | | |
| End-to-end cycle time (median / p90) | | | |
| Current human accuracy / QA pass rate | | | |
| Escalation / rework rate | | | |
| Estimated cost per case | | | |

## 6. Target Workflow & Architecture *(Populated in `fde-design` — Step 03)*
- Reference: `fde-docs/03-target-architecture.md`
- Summary of deterministic vs. agentic split and HITL checkpoints.

## 7. Agent Platform & Security Boundaries *(Populated in `fde-design` — Step 04)*
- Reference: `fde-docs/03-target-architecture.md`
- Runtime, hosting/data-residency, MCP servers, audit logging.

## 8. Acceptance Criteria & Guardrails *(Populated in `fde-design` — Step 05)*
- Reference: `fde-docs/04-acceptance-criteria.md`
- Accuracy bar, Tier-0 critical errors, entitlements, sign-off status.

## 9. Open Questions & Decisions Log
| ID | Question / Ambiguity | Owner | Due Date | Resolution |
| :--- | :--- | :--- | :--- | :--- |
| Q-01 | | | | |
