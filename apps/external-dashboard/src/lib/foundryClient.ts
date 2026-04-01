import type { GovernmentContract, ComplianceObligation, POAandM } from "../types/ontology";

type QueryResult<T> = {
  data: T[];
  nextPageToken?: string;
};

type Queryable<T> = {
  where: (filters: unknown) => Queryable<T>;
  orderBy: (sorting: unknown) => Queryable<T>;
  fetchPage: (args?: { $pageSize?: number; $pageToken?: string }) => Promise<QueryResult<T>>;
  subscribe: (args: { onChange: (records: T[]) => void }) => { unsubscribe: () => void };
};

export type FoundryRuntimeClient = {
  GovernmentContract: Queryable<GovernmentContract>;
  ComplianceObligation: Queryable<ComplianceObligation>;
  POAandM: Queryable<POAandM>;
};

type Config = {
  clientId?: string;
  apiUrl?: string;
};

function createMemoryQueryable<T>(): Queryable<T> {
  const rows: T[] = [];
  return {
    where: () => createMemoryQueryable<T>(),
    orderBy: () => createMemoryQueryable<T>(),
    fetchPage: async () => ({ data: rows }),
    subscribe: ({ onChange }) => {
      onChange(rows);
      return { unsubscribe: () => undefined };
    },
  };
}

export function createFoundryClient(_config: Config): FoundryRuntimeClient {
  return {
    GovernmentContract: createMemoryQueryable<GovernmentContract>(),
    ComplianceObligation: createMemoryQueryable<ComplianceObligation>(),
    POAandM: createMemoryQueryable<POAandM>(),
  };
}

export async function fetchAllPages<T>(queryable: Queryable<T>, pageSize = 50): Promise<T[]> {
  const rows: T[] = [];
  let nextPageToken: string | undefined;

  do {
    const page = await queryable.fetchPage({ $pageSize: pageSize, $pageToken: nextPageToken });
    rows.push(...page.data);
    nextPageToken = page.nextPageToken;
  } while (nextPageToken);

  return rows;
}

