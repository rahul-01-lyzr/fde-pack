---
name: fde-build-eval
description: >-
  Executes Phase 3A (Steps 06-08): builds a day-zero agent prototype from four
  core primitives, constructs a frozen real-production Golden Dataset and
  calibrated evaluation harness, and runs disciplined hill-climbing iterations
  via trace analysis until Step 05 acceptance criteria pass. Use when building
  an initial agent prototype, creating golden eval datasets or LLM-as-judge
  rubrics, analyzing agent failure traces, or hill-climbing accuracy.
---

# Phase 3A: Build Prototype, Create Evals & Hill-Climb (Steps 06–08)

A working prototype takes days; **proving it works reliably on messy real-world cases** is what separates a demo from a production agent. This skill covers the iterative build-and-prove engine:
- **Step 06:** Build a day-zero prototype fast using 4 clean primitives and put it in front of SMEs immediately.
- **Step 07:** Create a versioned **Golden Dataset** from **frozen snapshots of real production data** (never purely synthetic or cherry-picked happy paths) and a calibrated grading harness.
- **Step 08:** Run a disciplined **hill-climbing loop**—inspecting full execution traces, clustering failure modes, fixing Tier-0 critical errors and highest-frequency failures first, and verifying zero regression.

## Prerequisites
Read `fde-docs/02-ard.md`, `fde-docs/02-agent-sop.md`, `fde-docs/03-target-architecture.md`, and `fde-docs/04-acceptance-criteria.md`. If `04-acceptance-criteria.md` is missing or unlocked, warn the user before starting Step 07/08 so you do not optimize against a moving target.

## Workflow

### Step 06: Build the Day-Zero Prototype (Days, Not Weeks)
Assemble the prototype around **four explicit, decoupled primitives**:
1. **System Prompt:** Role, authority boundaries, citation rules, output contract, and escalation mandate.
2. **Skills / Agent SOP:** Structured task procedures translated from `fde-docs/02-agent-sop.md` (`MUST` / `MUST NOT` / `ESCALATE IF`).
3. **Tools / MCP:** Minimal read-only connectors (or realistic fixture-backed mocks matching the exact Step 04 schemas while prod credentials clear).
4. **Domain Knowledge:** Policy documents, lookup tables, and reference examples retrieved cleanly (keep context focused and auditable).

**Critical rule:** Put the running prototype in front of SMEs on **5–10 real anonymized cases** immediately. Watching an agent run on real cases surfaces hidden requirements 10x faster than another week of spec reviews. Update `02-agent-sop.md` with what SMEs catch.

### Step 07: Create the Evals & Frozen Golden Dataset
Document the eval harness in `fde-docs/05-eval-spec.md` using [golden-dataset-schema.md](./references/golden-dataset-schema.md) and [eval-rubric-template.md](./references/eval-rubric-template.md):
1. **Freeze real production snapshots:** Pull historical cases directly from systems of record—including **both the input payload and the frozen tool-response snapshots** at that point in time so runs are repeatable and deterministic.
2. **Stratify the dataset** (never only happy paths):
   - ~50–60% representative routine cases
   - ~25–30% complex / multi-policy / messy edge cases
   - ~10–15% escalation, out-of-scope, missing-data, and adversarial / Tier-0 critical-error probes
3. **Hold out a blind test split:** Keep a strict `dev` set (for trace inspection & hill-climbing) separate from a `holdout` set (touched only at milestone checks) to prevent prompt overfitting.
4. **Build a hybrid grader stack:**
   - **Deterministic graders first** (JSON schema validity, exact IDs/math, prohibited actions, citation presence, Tier-0 policy rules).
   - **LLM-as-judge** only for semantic/reasoning criteria—always using binary/anchored rubrics tied to `04-acceptance-criteria.md`.
   - **SME calibration:** Have SMEs blindly grade 20–30 cases and measure inter-rater agreement with the automated judge (target >= 85–90% agreement; fix the rubric before trusting the judge).

### Step 08: Hill-Climb to Acceptance Criteria
Maintain a structured experiment log in `fde-docs/06-hillclimbing-log.md` using [hillclimbing-log-template.md](./references/hillclimbing-log-template.md). Repeat until all Step 05 offline thresholds clear:
1. **Run the eval suite** against pinned `(prompt_version, sop_version, tool_version, model_id)` and capture full execution traces (messages, tool calls, tool responses, grader verdicts, latency, cost).
2. **Read the traces—do not guess from aggregate scores.** Classify every failure into a root-cause bucket:
   - `SOP / Prompt Ambiguity` (missing or vague policy rule)
   - `Tool / Schema Gap` (tool returned noisy/missing fields or unclear errors)
   - `Context / Retrieval Miss` (relevant policy or record not surfaced)
   - `Deterministic Gap` (math/validation/policy check should be moved into code, not prompt!)
   - `Eval / Label Defect` (golden label or judge rubric was wrong—verify with SME!)
   - `Model Reasoning Error` (all info present, model misapplied rule)
3. **Fix in strict priority order:**
   - **Priority 1:** Any **Tier-0 critical error** (prefer deterministic code guardrails over prompt wording alone).
   - **Priority 2:** The **single highest-frequency failure cluster** on `dev`.
   - **Change one coherent lever per iteration** so you know what actually moved the score.
4. **Re-run full `dev` suite** to confirm the fix worked without regressing other categories. Once `dev` clears Step 05 targets, run the untouched `holdout` split once to confirm generalization.

## Verification Checklist
- [ ] Prototype cleanly separates System Prompt, Agent SOP/Skills, Tools/MCP, and Domain Knowledge—and was demoed to SMEs on real cases.
- [ ] Golden dataset uses **frozen real production snapshots** (not purely synthetic prompts) with a separate `dev` and `holdout` split.
- [ ] Automated graders are calibrated against blind SME grades on 20+ cases.
- [ ] `fde-docs/06-hillclimbing-log.md` shows trace-backed iterations ending with `holdout` clearing Step 05 accuracy targets and **0 Tier-0 critical errors**.
