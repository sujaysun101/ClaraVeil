# Ontology Setup

ClaraVeil uses five core object types and five links.

## Creation Order

1. `ContractClause`
2. `GovernmentContract`
3. `ComplianceObligation`
4. `POAandM`
5. `SubcontractorFlowdown`
6. Links and derived properties

## Object Types

### GovernmentContract

| Property | Type | Notes |
| --- | --- | --- |
| `contractNumber` | string | Primary key |
| `contractingAgency` | string | |
| `contractTitle` | string | |
| `contractType` | string enum | `Prime`, `Subcontract`, `IDIQ`, `BPA` |
| `primeContractor` | string | |
| `contractValue` | double | |
| `popStart` | date | UTC date |
| `popEnd` | date | UTC date |
| `cmmcLevelRequired` | integer | `1`, `2`, `3` |
| `cmmcCurrentStatus` | string enum | `Not Started`, `Conditional`, `Final`, `Expired` |
| `sprsScore` | integer | -203 to 110 |
| `lastSprsAffirmationDate` | date | UTC date |
| `nextAffirmationDue` | date | Derived from affirmation date + 1 year |
| `cuiPresent` | boolean | |
| `fciPresent` | boolean | |
| `contractDocumentRid` | string | Media set item RID |
| `overallComplianceScore` | integer | Computed 0 to 100 |
| `status` | string enum | `Active`, `Expired`, `Pending Award`, `Suspended` |

Recommended filters/indexes: `status`, `overallComplianceScore`, `nextAffirmationDue`, `contractingAgency`, `cmmcLevelRequired`.

### ContractClause

| Property | Type | Notes |
| --- | --- | --- |
| `clauseId` | string | Primary key |
| `clauseNumber` | string | Example: `52.204-21` |
| `clauseFamily` | string enum | `FAR`, `DFARS`, `CMMC` |
| `clauseTitle` | string | |
| `obligationSummary` | string | Plain-English summary |
| `evidenceRequired` | string | |
| `renewalFrequency` | string enum | `Annual`, `One-time`, `Continuous`, `Per-contract` |
| `isFlowDown` | boolean | |
| `riskLevel` | string enum | `Critical`, `High`, `Medium`, `Low` |

Recommended filters/indexes: `clauseFamily`, `riskLevel`, `isFlowDown`, `clauseNumber`.

### ComplianceObligation

| Property | Type | Notes |
| --- | --- | --- |
| `obligationId` | string | Primary key |
| `contractNumber` | string | Links to `GovernmentContract` |
| `clauseId` | string | Links to `ContractClause` |
| `obligationText` | string | Extracted verbatim |
| `dueDate` | date | UTC date |
| `status` | string enum | `Compliant`, `At Risk`, `Non-Compliant`, `Pending Review` |
| `evidenceFileRid` | string | Media set item RID |
| `assignedOwner` | string | User or team alias |
| `lastReviewedDate` | date | UTC date |
| `notes` | string | Includes AI analysis output |

Recommended filters/indexes: `contractNumber`, `status`, `dueDate`, `assignedOwner`, `clauseId`.

### POAandM

| Property | Type | Notes |
| --- | --- | --- |
| `poamId` | string | Primary key |
| `contractNumber` | string | |
| `obligationId` | string | |
| `vulnerability` | string | |
| `mitigationPlan` | string | |
| `targetCompletionDate` | date | UTC date |
| `actualCompletionDate` | date | UTC date |
| `status` | string enum | `Open`, `In Progress`, `Closed`, `Overdue` |
| `riskScore` | integer | 1 to 10 |
| `conditionalWindowExpiry` | date | 180-day conditional deadline |

Recommended filters/indexes: `contractNumber`, `status`, `conditionalWindowExpiry`, `riskScore`.

### SubcontractorFlowdown

| Property | Type | Notes |
| --- | --- | --- |
| `flowdownId` | string | Primary key |
| `contractNumber` | string | |
| `subcontractorName` | string | |
| `subcontractorSAMUEI` | string | |
| `cmmcLevelRequired` | integer | |
| `flowdownClauses` | string | Comma-separated `clauseId` values |
| `verificationStatus` | string enum | `Verified`, `Pending`, `Failed`, `Not Required` |
| `lastVerificationDate` | date | UTC date |

Recommended filters/indexes: `contractNumber`, `verificationStatus`, `subcontractorSAMUEI`.

## Links

- `GovernmentContract -> ComplianceObligation`
  - one-to-many
  - via `contractNumber`
- `GovernmentContract -> POAandM`
  - one-to-many
- `GovernmentContract -> SubcontractorFlowdown`
  - one-to-many
- `ComplianceObligation -> ContractClause`
  - many-to-one
  - via `clauseId`
- `ComplianceObligation -> POAandM`
  - one-to-one
  - via `obligationId`

## Derived Values

- `GovernmentContract.nextAffirmationDue = lastSprsAffirmationDate + 365 days`
- `GovernmentContract.overallComplianceScore = round((compliant_obligations / total_obligations) * 100)`
- `POAandM.conditionalWindowExpiry` should be derived from contract conditional status start when available; seed data may set it directly for demo use.

