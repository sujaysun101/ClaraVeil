type FetchPageResult<T> = {
  data: T[];
  nextPageToken?: string | undefined;
};

type ObjectSet<T> = {
  where: (query: unknown) => ObjectSet<T>;
  orderBy?: (order: unknown) => ObjectSet<T>;
  fetchPage: (args?: { $pageSize?: number; $pageToken?: string }) => Promise<FetchPageResult<T>>;
};

type FoundryClient = <T>(objectType: unknown) => ObjectSet<T>;

type ComplianceObligation = {
  obligationId: string;
  contractNumber: string;
  clauseId: string;
  status: string;
  dueDate?: string;
  assignedOwner?: string;
};

type POAandM = {
  poamId: string;
  contractNumber: string;
  status: string;
  riskScore: number;
  conditionalWindowExpiry?: string;
};

type GovernmentContract = {
  contractNumber: string;
  contractTitle: string;
  nextAffirmationDue?: string;
  overallComplianceScore: number;
};

async function fetchAllPages<T>(objectSet: ObjectSet<T>, pageSize = 100): Promise<T[]> {
  const rows: T[] = [];
  let nextPageToken: string | undefined;
  do {
    const page = await objectSet.fetchPage({ $pageSize: pageSize, $pageToken: nextPageToken });
    rows.push(...page.data);
    nextPageToken = page.nextPageToken;
  } while (nextPageToken);
  return rows;
}

export async function buildComplianceAdvisorContext(
  client: FoundryClient,
  ontology: {
    ComplianceObligation: unknown;
    POAandM: unknown;
    GovernmentContract: unknown;
  },
): Promise<string> {
  const obligations = await fetchAllPages(
    client<ComplianceObligation>(ontology.ComplianceObligation).where({
      status: { $in: ["At Risk", "Non-Compliant"] },
    }),
  );

  const poams = await fetchAllPages(
    client<POAandM>(ontology.POAandM).where({
      status: { $in: ["Open", "Overdue"] },
    }),
  );

  const sixtyDaysFromNow = new Date(Date.now() + 60 * 24 * 60 * 60 * 1000).toISOString().slice(0, 10);
  const contracts = await fetchAllPages(
    client<GovernmentContract>(ontology.GovernmentContract).where({
      nextAffirmationDue: { $lte: sixtyDaysFromNow },
    }),
  );

  return [
    "AT-RISK OBLIGATIONS:",
    obligations.length > 0
      ? obligations
          .map(
            (item) =>
              `- ${item.contractNumber} | ${item.clauseId} | ${item.status} | due ${item.dueDate ?? "N/A"} | owner ${item.assignedOwner ?? "Unassigned"}`,
          )
          .join("\n")
      : "- none",
    "",
    "OPEN OR OVERDUE POAMS:",
    poams.length > 0
      ? poams
          .map(
            (item) =>
              `- ${item.contractNumber} | ${item.poamId} | ${item.status} | risk ${item.riskScore} | window ${item.conditionalWindowExpiry ?? "N/A"}`,
          )
          .join("\n")
      : "- none",
    "",
    "UPCOMING AFFIRMATIONS:",
    contracts.length > 0
      ? contracts
          .map(
            (item) =>
              `- ${item.contractNumber} | ${item.contractTitle} | score ${item.overallComplianceScore} | affirmation due ${item.nextAffirmationDue ?? "N/A"}`,
          )
          .join("\n")
      : "- none",
  ].join("\n");
}

