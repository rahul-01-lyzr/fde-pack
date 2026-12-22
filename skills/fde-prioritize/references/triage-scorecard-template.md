# Use-Case Triage Scorecard (Phase 1 — Step 01)

- **Candidate Use Case:** <Name>
- **Business Unit / Sponsor:** <Name>
- **Reviewer(s):** <Names>
- **Date:** <YYYY-MM-DD>
- **Routing Verdict:** `BUILD NOW` | `DELAY (UNBLOCK FIRST)` | `REDIRECT (NON-AGENT)` | `BACKLOG / REJECT`

## 1. Non-Agent Alternative Check (Must Complete First)

| Alternative | Could It Solve >=80% of the Problem? | Why / Why Not? |
| :--- | :--- | :--- |
| Deterministic code / rules engine / SQL | Yes / No | |
| Traditional ML / classifier / OCR | Yes / No | |
| Single LLM call / fixed prompt chain | Yes / No | |
| **Agentic loop (dynamic tool use & reasoning)** | **Required / Overkill** | |

## 2. The 10-Question Fit Matrix

Score each question **0** (No / Blocker), **1** (Partial / Needs work), or **2** (Strong Yes). Mark unverified items `UNKNOWN`.

### Check 1: Technical & Commercial Shape (Max 10)
| # | Question | Score (0–2) | Evidence / Notes |
| :--- | :--- | :---: | :--- |
| 1 | **Ambiguity & judgment:** Does the task require interpreting unstructured inputs, policies, or exceptions that cannot be cleanly hardcoded? | | |
| 2 | **Dynamic multi-step execution:** Does it require selecting tools, cross-checking sources, or iterating based on intermediate findings? | | |
| 3 | **Verifiability:** Can an SME objectively grade outputs using a clear rubric (and do ground-truth historical cases exist)? | | |
| 4 | **Commercial value:** Does volume x time/cost saved (or revenue/risk impact) materially exceed build + eval + ongoing LLM/ops cost? | | |
| 5 | **Bounded failure blast radius:** Can critical errors be prevented or intercepted via read-only boundaries, deterministic checks, or HITL gates? | | |
| | **Check 1 Subtotal** | **/10** | *(Target >= 7; any 0 on Q3 or Q5 is a hard stop)* |

### Check 2: Operational Readiness (Max 10)
| # | Question | Score (0–2) | Evidence / Notes |
| :--- | :--- | :---: | :--- |
| 6 | **Named decision sponsor:** Is there a single executive/business owner empowered to approve scope and go-live? | | |
| 7 | **SME bandwidth:** Are frontline SMEs explicitly allocated (2–4 hrs/wk) for discovery, golden-set grading, and shadow mode? | | |
| 8 | **System & data access:** Are APIs/DBs/MCP endpoints accessible—and can frozen historical production snapshots be exported safely? | | |
| 9 | **Governance alignment:** Are Security, Privacy, Risk, and Compliance stakeholders identified and willing to lock criteria before build? | | |
| 10 | **Post-launch ownership:** Is there a realistic technical + business team to own maintenance, model upgrades, and monitoring? | | |
| | **Check 2 Subtotal** | **/10** | *(Target >= 7; any 0 triggers DELAY until unblocked)* |

## 3. Routing Decision & Rationale

- **Decision:** <BUILD NOW / DELAY / REDIRECT / BACKLOG>
- **Why:** <2–4 concise bullets grounded in the scores above>

## 4. Prerequisite Actions (If BUILD NOW or DELAY)

| Action | Owner | Target Date | Blocks Which Phase? |
| :--- | :--- | :--- | :--- |
| | | | |
