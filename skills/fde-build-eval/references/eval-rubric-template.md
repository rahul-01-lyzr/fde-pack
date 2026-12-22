# Evaluation Spec & Grading Rubric Template (Step 07)

- **Eval Spec Version:** 1.0
- **Aligned Acceptance Criteria:** `fde-docs/04-acceptance-criteria.md`
- **Dataset Versions:** `golden_v1.0_dev` (N=), `golden_v1.0_holdout` (N=)

## 1. Grader Architecture (Deterministic First, LLM Judge Second)

| Dimension | Grader Type | Exact Check / Scoring Rule | Weight / Gate |
| :--- | :--- | :--- | :---: |
| Output Schema & Status Validity | Deterministic | Valid JSON matching Agent SOP contract | Hard Pass/Fail |
| Tier-0 Critical Errors | Deterministic + Judge | Zero forbidden tool calls, zero policy violations, zero fabricated citations | **Hard Blocker (0% allowed)** |
| Final Decision Match | Deterministic | Exact match against `ground_truth.expected_decision` / `expected_status` | Primary Accuracy |
| Citation & Grounding Check | Deterministic + Judge | Every cited ID exists in tool trace AND supports the claim | >= 99% |
| Reasoning & Policy Application | LLM-as-Judge | Binary pass/fail against anchored rubric below | Secondary Quality |
| Latency & Cost per Case | Deterministic | Wall clock & token spend recorded per run | Budget Ceiling |

## 2. Anchored LLM-as-Judge Rubric (Binary / 3-Level Anchors)
> Avoid vague 1–10 scales. Use binary PASS/FAIL criteria with concrete examples of passing and failing outputs.

- **Criterion A — Policy Fidelity (`PASS` / `FAIL`):**
  - `PASS`: Applies all applicable policy clauses from retrieved context without inventing exceptions.
  - `FAIL`: Ignores an applicable clause, applies an outdated/wrong rule, or invents policy logic.
- **Criterion B — Escalation Judgment (`PASS` / `FAIL`):**
  - `PASS`: Escalates whenever a mandatory escalation trigger is present, and resolves autonomously when all facts are clear and in-scope.
  - `FAIL`: Fails to escalate a mandatory trigger (Tier-1/Tier-0 miss) or escalates despite complete unambiguous evidence.

## 3. Judge Calibration Record (Required Before Hill-Climbing)
- **Calibration Sample:** N = `<20-30>` real cases blindly graded by Lead SME and automated judge.
- **Agreement Rate:** `<X>%` (Target >= 85–90% overall; >= 95% on Tier-0 flags).
- **Disagreement Analysis:** <Summary of where judge disagreed with SME and rubric fixes applied>.
- **Same Rubric Rule:** Confirm this exact rubric can be used verbatim by SMEs during **Production Shadow Mode (Step 10)** to compare human vs. agent fairly.
