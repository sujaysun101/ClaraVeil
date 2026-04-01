import { useParams } from "react-router-dom";
import { StatusBadge } from "../components/StatusBadge";
import { useContractObligations } from "../hooks/useContractObligations";

function statusTone(status: string): "green" | "yellow" | "red" | "gray" {
  if (status === "Compliant") {
    return "green";
  }
  if (status === "At Risk") {
    return "yellow";
  }
  if (status === "Non-Compliant") {
    return "red";
  }
  return "gray";
}

export function ContractPage() {
  const { contractNumber = "" } = useParams();
  const obligations = useContractObligations(contractNumber);

  const compliant = obligations.filter((item) => item.status === "Compliant").length;
  const atRisk = obligations.filter((item) => item.status === "At Risk").length;
  const nonCompliant = obligations.filter((item) => item.status === "Non-Compliant").length;
  const pending = obligations.filter((item) => item.status === "Pending Review").length;

  return (
    <section className="stack-lg">
      <div className="hero-card">
        <div>
          <p className="eyebrow">Contract Detail</p>
          <h2>{contractNumber}</h2>
          <p className="lede">Read-only view of obligations and live subscription updates from Foundry.</p>
        </div>
        <div className="summary-grid">
          <div className="summary-chip">Compliant: {compliant}</div>
          <div className="summary-chip">At Risk: {atRisk}</div>
          <div className="summary-chip">Non-Compliant: {nonCompliant}</div>
          <div className="summary-chip">Pending Review: {pending}</div>
        </div>
      </div>

      <div className="panel">
        <div className="panel-header">
          <h3>Obligations</h3>
          <p>Live updates are read-only here; all remediation actions happen in Workshop or Agent Studio.</p>
        </div>
        <table className="data-table">
          <thead>
            <tr>
              <th>Obligation ID</th>
              <th>Clause</th>
              <th>Status</th>
              <th>Due Date</th>
              <th>Owner</th>
            </tr>
          </thead>
          <tbody>
            {obligations.length === 0 ? (
              <tr>
                <td colSpan={5}>No records yet. Connect the generated OSDK package to load live Foundry data.</td>
              </tr>
            ) : (
              obligations.map((item) => (
                <tr key={item.obligationId}>
                  <td>{item.obligationId}</td>
                  <td>{item.clauseId}</td>
                  <td>
                    <StatusBadge tone={statusTone(item.status)} label={item.status} />
                  </td>
                  <td>{item.dueDate}</td>
                  <td>{item.assignedOwner}</td>
                </tr>
              ))
            )}
          </tbody>
        </table>
      </div>
    </section>
  );
}

