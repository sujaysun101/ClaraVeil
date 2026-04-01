# Agent Actions

## updateObligationStatus

- Input: `obligationId`, `status`
- Validation:
  - status must be one of `Compliant`, `At Risk`, `Non-Compliant`, `Pending Review`
  - obligation must exist
- Output:
  - updated obligation ID
  - previous status
  - new status
  - timestamp in UTC

## createPOAM

- Input: `obligationId`
- Validation:
  - obligation exists
  - obligation status is `Non-Compliant`
- Behavior:
  - invokes `generatePOAM`
  - validates strict JSON
  - writes a new `POAandM` object
- Output:
  - `poamId`
  - linked `obligationId`
  - `targetCompletionDate`

## markAffirmationComplete

- Input: `contractNumber`
- Behavior:
  - set `lastSprsAffirmationDate` to current UTC date
  - recompute `nextAffirmationDue`
- Output:
  - `contractNumber`
  - `lastSprsAffirmationDate`
  - `nextAffirmationDue`

