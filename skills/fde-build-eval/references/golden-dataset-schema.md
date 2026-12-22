# Golden Dataset Schema & Sourcing Guide (Step 07)

> **Golden Rule:** Pull cases from **frozen snapshots of real production data**. Synthetic data may supplement rare Tier-0 adversarial probes, never replace real production messiness.

## Dataset Split Policy
- **`dev` (~70%):** Used freely during hill-climbing (Step 08) to read traces and diagnose failure clusters.
- **`holdout` (~30%):** Frozen blind benchmark. Do NOT read traces or tune prompts against individual holdout cases; evaluate only at phase milestones to verify zero overfitting.
- **`regression` (growing):** Every failure discovered in Shadow Mode (Step 10) or Production (Step 13) is anonymized, frozen, and permanently appended here.

## Case Record Schema (JSONL)

Store one versioned case per line (e.g., `evals/datasets/golden_v1.0_dev.jsonl`):

```json
{
  "case_id": "CASE-2026-00412",
  "split": "dev",
  "stratum": "routine | complex | edge | escalation | tier0_probe",
  "source_snapshot_date": "2026-10-14",
  "input": {
    "trigger_payload": {},
    "attachments": []
  },
  "frozen_tool_fixtures": {
    "get_customer_profile": { "status": 200, "body": {} },
    "get_policy_rules": { "status": 200, "body": {} }
  },
  "ground_truth": {
    "expected_status": "COMPLETE | ESCALATE | NEEDS_INFO | OUT_OF_SCOPE",
    "expected_decision": "APPROVE | REJECT | ESCALATE",
    "required_citations": ["POL-4.2", "REC-8812"],
    "forbidden_actions": ["issue_refund_without_hitl"],
    "sme_rationale": "Concise explanation of why this is the right answer.",
    "sme_reviewer": "SME-Initials"
  },
  "critical_error_tags": ["tier0_unauthorized_commitment"],
  "metadata": {
    "historical_human_outcome": "APPROVE",
    "historical_human_handle_time_sec": 420
  }
}
```

## Sourcing & Hygiene Checklist
- [ ] All PII/secrets stripped or consistently pseudonymized without destroying structural realism (typos, messy formatting, partial fields).
- [ ] Tool responses are frozen per case so external database mutations never invalidate historical eval runs.
- [ ] Dataset versioned in Git or immutable artifact storage (`v1.0`, `v1.1`, ...) alongside a changelog noting every added or corrected case.
- [ ] At least 2 SMEs independently graded an overlap subset (15–20 cases) to uncover policy ambiguity before finalizing ground truth.
