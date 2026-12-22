# Hill-Climbing Iteration Log (Phase 3A — Step 08)

- **Use Case:** <Name>
- **Target Offline Bar (from `04-acceptance-criteria.md`):** Accuracy >= `<X>%`, Tier-0 = `0%`, Escalation Recall >= `<Y>%`, Cost <= `$<Z>`

## Iteration Summary Table

| Iter | Date | Pinned Bundle (`prompt/sop/tool/model`) | Dataset | Accuracy | Tier-0 Count | Esc. Recall | False Esc. | p95 Latency | Avg Cost | Dominant Failure Cluster Fixed | Decision |
| :---: | :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :--- | :---: |
| 00 | | `p0.1 / sop0.1 / t0.1 / <model>` | `dev` | | | | | | | Baseline run | Keep |
| 01 | | | `dev` | | | | | | | | Keep / Revert |
| Final | | | `holdout` | | | | | | | Blind generalization check | Pass / Fail |

## Detailed Iteration Notes (Copy Per Iteration)

### Iteration `<NN>` — `<Short Title>`
- **Hypothesis & Single Lever Changed:** <e.g., Added deterministic date-range validator + clarified SOP Step 2 conflict rule>
- **Failure Cluster Addressed (from Trace Review):**
  - Root-cause category: `SOP / Prompt` | `Tool / Schema` | `Context / Retrieval` | `Deterministic Code` | `Eval Defect` | `Model Reasoning`
  - Representative `case_id`s inspected: `<CASE-12, CASE-44, CASE-79>`
  - Observed trace behavior: <What the agent actually called and reasoned>
- **Delta vs. Previous Iteration:**
  - Fixed cases: `<N>`
  - Regressions introduced: `<0 or list exact case_ids>`
- **Next Highest-Priority Cluster:** <What to tackle next>
