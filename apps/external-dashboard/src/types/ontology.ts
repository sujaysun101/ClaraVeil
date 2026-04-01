export type GovernmentContract = {
  contractNumber: string;
  contractingAgency: string;
  contractTitle: string;
  contractType: "Prime" | "Subcontract" | "IDIQ" | "BPA";
  primeContractor: string;
  contractValue: number;
  popStart: string;
  popEnd: string;
  cmmcLevelRequired: 1 | 2 | 3;
  cmmcCurrentStatus: "Not Started" | "Conditional" | "Final" | "Expired";
  sprsScore: number;
  lastSprsAffirmationDate: string;
  nextAffirmationDue: string;
  cuiPresent: boolean;
  fciPresent: boolean;
  contractDocumentRid: string;
  overallComplianceScore: number;
  status: "Active" | "Expired" | "Pending Award" | "Suspended";
};

export type ComplianceObligation = {
  obligationId: string;
  contractNumber: string;
  clauseId: string;
  obligationText: string;
  dueDate: string;
  status: "Compliant" | "At Risk" | "Non-Compliant" | "Pending Review";
  evidenceFileRid: string;
  assignedOwner: string;
  lastReviewedDate: string;
  notes: string;
};

export type POAandM = {
  poamId: string;
  contractNumber: string;
  obligationId: string;
  vulnerability: string;
  mitigationPlan: string;
  targetCompletionDate: string;
  actualCompletionDate: string;
  status: "Open" | "In Progress" | "Closed" | "Overdue";
  riskScore: number;
  conditionalWindowExpiry: string;
};

