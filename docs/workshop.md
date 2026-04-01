# Workshop Build Guide

ClaraVeil Workshop is the primary operational application for compliance officers and contract managers.

## Design Rules

- Use a clear hierarchy with KPI cards first, operational tables second, and deep analysis third.
- Keep action buttons contextual.
- Use consistent status colors:
  - green: compliant
  - yellow: at risk
  - red: non-compliant or urgent
  - gray: pending review

## Page 1: Dashboard

- Full-width header with organization name, app title, and last refresh timestamp
- Top row KPI cards:
  - Total Active Contracts
  - Contracts At Risk
  - Open POA&Ms
  - Days to Next SPRS Affirmation
- Charts row:
  - bar chart for score distribution
  - donut chart for obligation status mix
- At-risk table:
  - filter `overallComplianceScore < 80 OR nextAffirmationDue <= 30 days`
  - row click opens Contract Detail
  - action button runs gap analysis across linked obligations

## Page 2: Contract Detail

Tabs:

- `Obligations`
  - row actions: analyze gap, create POA&M, upload evidence
  - `Create POA&M` visible only when status is `Non-Compliant`
- `POA&Ms`
  - highlight expiry urgency based on `conditionalWindowExpiry`
  - include `Export POA&M Package`
- `Subcontractor Flowdown`
  - include `Check Flowdown Requirements`
- `ClaraVeil AI Advisor`
  - embed the Agent Studio widget
  - prefill contract-specific kickoff prompt

## Page 3: Clause Library

- searchable table of `ContractClause`
- filter by `clauseFamily`, `riskLevel`, and `isFlowDown`
- side panel shows summary, evidence, and renewal expectations

## Page 4: Upload & Process

1. Upload PDF to `contract-documents`
2. Enter contract metadata
3. Trigger extraction
4. Review extracted rows in staging
5. Approve or reject clauses
6. Finalize approved obligations into Ontology

Reference component mapping: [foundry/workshop/component-map.md](../foundry/workshop/component-map.md)

