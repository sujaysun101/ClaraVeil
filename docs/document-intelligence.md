# Document Intelligence Pipeline

## Media Set

Create a Foundry Media Set named `contract-documents`.

- Allowed content: contract PDFs
- Suggested metadata: `contractNumber`, `agency`, `uploadedBy`, `uploadedAt`

## Primary Path: AIP Document Intelligence

Use Vision LLM extraction with the following prompt:

```text
You are a government contract analyst. Extract ALL compliance clauses from this contract document. For each clause found, extract: (1) the clause number (e.g. FAR 52.204-21), (2) clause title, (3) the full obligation text as written in the contract, (4) any due dates or renewal periods mentioned, (5) whether it has a subcontractor flowdown requirement. Format as JSON array with fields: clauseNumber, clauseTitle, obligationText, dueDate, hasFlowdown.
```

Expected output contract:

- JSON array
- Each row contains:
  - `clauseNumber`
  - `clauseTitle`
  - `obligationText`
  - `dueDate`
  - `hasFlowdown`

Use [foundry/schemas/clause-extraction.schema.json](../foundry/schemas/clause-extraction.schema.json) as the validation reference.

## Post-Processing Transform

Use [foundry/transforms/compliance_pipeline.py](../foundry/transforms/compliance_pipeline.py) to:

1. Read extraction rows.
2. Normalize clause identifiers.
3. Match extracted clauses to `ContractClause`.
4. Stage `ComplianceObligation` rows with `status = Pending Review`.
5. Recompute `overallComplianceScore`.
6. Publish approved obligations after human review.

## Developer Tier Fallback

If Document Intelligence is not available:

1. Extract text with `PyPDF2`.
2. Call a Palantir-provided LLM using `palantir_models`.
3. Reuse the exact same extraction prompt and row schema.
4. Feed the result into the same post-processing transform.

Implementation reference: [foundry/transforms/fallback_extraction.py](../foundry/transforms/fallback_extraction.py)

## Review Gate

Do not immediately publish all extracted obligations to production objects.

- Route extracted rows to a staging review table.
- Let users approve or reject each clause in Workshop Page 4.
- Only approved rows should become final `ComplianceObligation` objects.

