import { Link } from "react-router-dom";
import { StatusBadge } from "../components/StatusBadge";
import { daysUntil } from "../lib/date";
import type { GovernmentContract } from "../types/ontology";

const SAMPLE_CONTRACTS: GovernmentContract[] = [
  {
    contractNumber: "N00024-25-C-4418",
    contractingAgency: "Department of the Navy",
    contractTitle: "Shipyard Cyber Resilience Subcontract",
    contractType: "Subcontract",
    primeContractor: "Mariner Defense Fabrication",
    contractValue: 24300000,
    popStart: "2026-01-31",
    popEnd: "2027-08-14",
    cmmcLevelRequired: 2,
    cmmcCurrentStatus: "Conditional",
    sprsScore: 38,
    lastSprsAffirmationDate: "2025-02-25",
    nextAffirmationDue: "2026-04-27",
    cuiPresent: true,
    fciPresent: true,
    contractDocumentRid: "",
    overallComplianceScore: 38,
    status: "Active",
  },
  {
    contractNumber: "W56HZV-25-D-0142",
    contractingAgency: "Department of the Army",
    contractTitle: "Contested Logistics Sustainment Analytics",
    contractType: "IDIQ",
    primeContractor: "North Forge Logistics",
    contractValue: 86400000,
    popStart: "2025-09-13",
    popEnd: "2028-03-31",
    cmmcLevelRequired: 2,
    cmmcCurrentStatus: "Conditional",
    sprsScore: 61,
    lastSprsAffirmationDate: "2025-04-27",
    nextAffirmationDue: "2026-04-26",
    cuiPresent: true,
    fciPresent: true,
    contractDocumentRid: "",
    overallComplianceScore: 61,
    status: "Active",
  },
  {
    contractNumber: "FA8750-25-F-9007",
    contractingAgency: "Department of the Air Force",
    contractTitle: "Mission Software Modernization Platform",
    contractType: "BPA",
    primeContractor: "Skyline Federal Software",
    contractValue: 45100000,
    popStart: "2025-11-02",
    popEnd: "2028-06-09",
    cmmcLevelRequired: 3,
    cmmcCurrentStatus: "Final",
    sprsScore: 81,
    lastSprsAffirmationDate: "2025-10-03",
    nextAffirmationDue: "2026-10-03",
    cuiPresent: true,
    fciPresent: true,
    contractDocumentRid: "",
    overallComplianceScore: 81,
    status: "Active",
  },
];

function scoreTone(score: number): "green" | "yellow" | "red" {
  if (score >= 80) {
    return "green";
  }
  if (score >= 60) {
    return "yellow";
  }
  return "red";
}

export function DashboardPage() {
  const contracts = [...SAMPLE_CONTRACTS].sort((a, b) => a.overallComplianceScore - b.overallComplianceScore);
  const nextAffirmationDays = Math.min(...contracts.map((item) => daysUntil(item.nextAffirmationDue)));

  return (
    <section className="stack-lg">
      <div className="hero-card">
        <div>
          <p className="eyebrow">Portfolio Summary</p>
          <h2>External compliance snapshot</h2>
          <p className="lede">
            This read-only dashboard is designed for auditors, customer stakeholders, and program leadership.
          </p>
        </div>
        <div className="metrics-grid">
          <article className="metric-card">
            <span>Total Active Contracts</span>
            <strong>{contracts.length}</strong>
          </article>
          <article className="metric-card warning">
            <span>Contracts At Risk</span>
            <strong>{contracts.filter((item) => item.overallComplianceScore < 70).length}</strong>
          </article>
          <article className="metric-card danger">
            <span>Open POA&amp;Ms</span>
            <strong>5</strong>
          </article>
          <article className="metric-card">
            <span>Days To Next SPRS Affirmation</span>
            <strong>{nextAffirmationDays}</strong>
          </article>
        </div>
      </div>

      <div className="panel">
        <div className="panel-header">
          <h3>Active contracts sorted worst first</h3>
          <p>Use the detailed view to review obligations, POA&amp;Ms, and export packages.</p>
        </div>
        <table className="data-table">
          <thead>
            <tr>
              <th>Contract #</th>
              <th>Agency</th>
              <th>CMMC</th>
              <th>SPRS</th>
              <th>Affirmation Due</th>
              <th>Score</th>
              <th></th>
            </tr>
          </thead>
          <tbody>
            {contracts.map((contract) => (
              <tr key={contract.contractNumber}>
                <td>{contract.contractNumber}</td>
                <td>{contract.contractingAgency}</td>
                <td>Level {contract.cmmcLevelRequired}</td>
                <td>{contract.sprsScore}</td>
                <td>{contract.nextAffirmationDue}</td>
                <td>
                  <StatusBadge tone={scoreTone(contract.overallComplianceScore)} label={`${contract.overallComplianceScore}`} />
                </td>
                <td>
                  <Link className="text-link" to={`/contract/${contract.contractNumber}`}>
                    Open
                  </Link>
                </td>
              </tr>
            ))}
          </tbody>
        </table>
      </div>
    </section>
  );
}

