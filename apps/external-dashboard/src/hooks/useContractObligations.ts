import { useEffect, useState } from "react";
import type { ComplianceObligation } from "../types/ontology";
import { createFoundryClient } from "../lib/foundryClient";

export function useContractObligations(contractNumber: string) {
  const [obligations, setObligations] = useState<ComplianceObligation[]>([]);

  useEffect(() => {
    const client = createFoundryClient({
      clientId: import.meta.env.VITE_FOUNDRY_CLIENT_ID,
      apiUrl: import.meta.env.VITE_FOUNDRY_API_URL,
    });

    const subscription = client.ComplianceObligation.where({
      contractNumber: { $eq: contractNumber },
    }).subscribe({
      onChange: setObligations,
    });

    return () => subscription.unsubscribe();
  }, [contractNumber]);

  return obligations;
}

