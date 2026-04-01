# AIP Logic Functions And Evals

The source of truth for prompts and eval fixtures is [foundry/logic/functions.yaml](../foundry/logic/functions.yaml).

## Determinism Guidance

- Use low-temperature settings where configurable.
- Require sectioned output for `analyzeComplianceGap`.
- Require strict JSON for `generatePOAM`.
- Clamp generated dates to `today_utc + 90 days`.
- Reject malformed JSON and retry once before surfacing an error.

## Eval Requirements

Each function includes at least 3 eval scenarios:

- healthy or mostly compliant case
- at-risk or approaching deadline case
- clearly non-compliant case

## Pass Criteria

### analyzeComplianceGap

- Mentions the clause
- Includes all four required sections
- Uses direct, plain-English action items
- Does not invent missing evidence

### generatePOAM

- Returns valid JSON
- `targetCompletionDate` is ISO `YYYY-MM-DD`
- Date is no more than 90 days ahead in UTC
- `riskScore` is integer `1-10`

### checkSubcontractorFlowdown

- Names only clauses present on the contract that actually require flowdown
- Explains sub obligations and verification expectations
- Calls out missing verification evidence explicitly

