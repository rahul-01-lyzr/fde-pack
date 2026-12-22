# Agent Standard Operating Procedure (Agent SOP): <Use Case Name>

> Unlike a human SOP, an Agent SOP must leave zero room for unstated tribal knowledge. Every step specifies exact inputs, required tool verifications, explicit decision rules (`MUST` / `SHOULD` / `MUST NOT`), and hard stop / escalation conditions.

- **SOP Version:** 0.1
- **Aligned ARD Version:** 0.1
- **SME Reviewer:** <Name>

## 1. Mission & Authority Boundaries
- **Role:** <Concise statement of what the agent produces>
- **Permitted Actions (Allowed):** <Read tools, draft creation, structured recommendation, etc.>
- **Prohibited Actions (MUST NOT):** <Direct external sends, unauthorized writes, policy overrides, fabricating missing fields>

## 2. Inputs & Pre-Flight Validation
Before reasoning over a case, the agent **MUST** verify:
1. Required fields present: `<field_a>`, `<field_b>`, `<case_id>`
2. Input format / schema valid.
- **STOP / ESCALATE IF:** Any mandatory input is missing, corrupted, or outside v1 scope -> emit `status: NEEDS_INFO` or `status: OUT_OF_SCOPE` with exact missing fields.

## 3. Step-by-Step Procedure

### Step 1: <Gather Ground Truth>
- **MUST** query `<tool_or_source_1>` using `<key>`.
- **MUST** cross-check `<field>` against `<tool_or_source_2>`.
- **Conflict Resolution Rule:** If Source A and Source B conflict on `<field>`, trust `<authoritative_source>` UNLESS `<condition>`, in which case **ESCALATE**.
- **Verification Check:** Confirm retrieved record ID matches case ID and timestamp is within `<freshness_window>`.

### Step 2: <Apply Policy & Decision Rules>
- **IF** `<explicit condition 1>` **THEN** `<outcome 1>`.
- **IF** `<explicit condition 2>` **THEN** `<outcome 2>`.
- **MUST NOT** infer or extrapolate `<restricted_attribute>` when absent from retrieved sources.

### Step 3: <Draft Output / Propose Action>
- Produce structured output matching the schema in Section 5.
- Every factual claim or policy determination **MUST** cite the exact retrieved source/tool output and policy clause.

## 4. Mandatory Escalation & Hard Stop Conditions
The agent **MUST** stop autonomous progression and route to a human reviewer (`status: ESCALATE`) whenever ANY of the following occur:
1. **Policy ambiguity:** Case falls into a gray area not explicitly resolved by documented rules.
2. **Source conflict / stale data:** Authoritative systems contradict each other or tool calls fail after `<N>` retries.
3. **High-risk / irreversible trigger:** `<Dollar threshold, VIP/regulated tier, legal/complaint keyword, etc.>`
4. **Loop budget exceeded:** Tool calls exceed `<max_steps>` without converging on verified ground truth.

## 5. Output Contract (Schema)
```json
{
  "case_id": "string",
  "status": "COMPLETE | ESCALATE | NEEDS_INFO | OUT_OF_SCOPE",
  "decision": "string | null",
  "confidence_signals": {
    "all_required_sources_verified": true,
    "conflicting_records_found": false
  },
  "citations": [
    { "source": "string", "reference_id": "string", "excerpt": "string" }
  ],
  "escalation_reason": "string | null",
  "recommended_action": "object | null"
}
```
