import type { ComplianceObligation, GovernmentContract, POAandM } from "../types/ontology";

export type ExportBundle = {
  exportedAt: string;
  contracts: GovernmentContract[];
  obligations: ComplianceObligation[];
  poams: POAandM[];
};

export function buildExportBundle(
  contracts: GovernmentContract[],
  obligations: ComplianceObligation[],
  poams: POAandM[],
): ExportBundle {
  return {
    exportedAt: new Date().toISOString(),
    contracts,
    obligations,
    poams,
  };
}

export function exportBundleToJson(bundle: ExportBundle): string {
  return JSON.stringify(bundle, null, 2);
}

export function exportBundleToCsv(bundle: ExportBundle): string {
  const header = [
    "contractNumber",
    "contractTitle",
    "overallComplianceScore",
    "nextAffirmationDue",
    "obligationId",
    "clauseId",
    "obligationStatus",
    "obligationDueDate",
    "evidenceFileRid",
    "poamId",
    "poamStatus",
    "poamTargetCompletionDate",
    "poamRiskScore",
  ];

  const poamsByObligation = new Map(bundle.poams.map((item) => [item.obligationId, item]));
  const contractsByNumber = new Map(bundle.contracts.map((item) => [item.contractNumber, item]));

  const rows = bundle.obligations.map((obligation) => {
    const contract = contractsByNumber.get(obligation.contractNumber);
    const poam = poamsByObligation.get(obligation.obligationId);
    return [
      obligation.contractNumber,
      contract?.contractTitle ?? "",
      String(contract?.overallComplianceScore ?? ""),
      contract?.nextAffirmationDue ?? "",
      obligation.obligationId,
      obligation.clauseId,
      obligation.status,
      obligation.dueDate,
      obligation.evidenceFileRid,
      poam?.poamId ?? "",
      poam?.status ?? "",
      poam?.targetCompletionDate ?? "",
      poam ? String(poam.riskScore) : "",
    ];
  });

  return [header, ...rows]
    .map((row) => row.map((cell) => `"${String(cell).replace(/"/g, '""')}"`).join(","))
    .join("\n");
}

