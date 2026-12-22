# Agent Sustainment & Operations Plan (Phase 5B — Step 13)

- **Use Case:** <Name>
- **Effective Date:** <YYYY-MM-DD>
- **Named Technical Owner (Long-Term):** <Name, Team>
- **Named SME / Business Owner (Long-Term):** <Name, Team>
- **Backup / On-Call Rotation:** <Rotation / Channel>

---

## 1. Dual Co-Ownership Charter
No AI agent survives if it remains dependent on the original temporary FDE build team.

- **Technical Owner Responsibilities:**
  - Production uptime, MCP/API integrations, security/credential rotation, and on-call incident response.
  - Maintaining the versioned agent bundle (`prompt`, `SOP/skills`, `tools`, `model_id`) and automated CI regression eval pipeline.
  - Monitoring latency, error rates, token consumption, and **cost-per-case**.
  - Evaluating and staging foundation model upgrades / deprecations.
- **SME / Business Owner Responsibilities:**
  - Updating `fde-docs/02-agent-sop.md` whenever business policies or regulations change.
  - Leading ongoing live QA sampling and grading overrides/escalations.
  - Curating the Golden Dataset (adding new production edge cases and retiring obsolete policy cases).
  - Co-approving every production release and HITL threshold change.

## 2. Staged Release & Regression Eval Policy
> **Zero Cowboy Edits:** Prompt changes, SOP edits, tool schema changes, retrieval updates, and model version upgrades are all production releases.

1. **Change Proposal:** Log change rationale and bump bundle version.
2. **Automated Regression Gate:** Run the full Golden Dataset (`dev` + `holdout` + `regression` cases).
   - **Hard Gate:** `0` Tier-0 critical errors, zero regression on previously fixed production bugs, and overall accuracy >= Step 05 bar.
3. **Canary / Shadow Verification (for major changes or model upgrades):** Run the candidate bundle in side-by-side shadow mode on live traffic for `<N>` cases before promoting to active traffic.
4. **Dual Sign-Off & Staged Promotion:** Tech Owner + SME Owner approve release; monitor first 24–48 hours closely.

## 3. Ongoing Monitoring & Drift Cadence

| Cadence | Activity | Owner | Action Trigger |
| :--- | :--- | :--- | :--- |
| **Real-Time (Automated)** | Error rate, tool failures, p95 latency, per-case cost, kill-switch alerts | Technical Owner | Immediate alert / auto-rollback if threshold breached |
| **Weekly** | Review human override reason codes, escalation rate shift, and stratified live QA sample (N=`<20-50>`) | SME Owner + Tech Owner | Freeze & add any new failure mode to Golden Dataset `regression` suite |
| **Monthly** | Business KPI review vs. Step 02 baseline (handle time, net cost/case, SLA, defect rate); cost optimization review | Business Sponsor + Co-Owners | Adjust HITL ratio, expand scope, or schedule targeted hill-climbing sprint |
| **Quarterly (or on Model Release)** | Model upgrade benchmark, security/entitlement audit, policy staleness review, rollback drill | Technical Owner + Infosec + SME | Promote newer model only after passing full regression + shadow check |

## 4. Feedback-to-Eval Loop (Preventing Silent Drift)
Every week:
1. Export all human overrides, escalations, and QA-flagged defects.
2. Cluster recurring failure patterns.
3. Anonymize and freeze representative failures (inputs + live tool responses + SME-verified ground truth) into `evals/datasets/golden_vX.Y_regression.jsonl`.
4. Fix via the staged release pipeline above—never patch production blindly.
