from __future__ import annotations

import argparse
import json
from dataclasses import asdict, dataclass
from datetime import date, timedelta
from pathlib import Path
from typing import Any


BASE_DATE = date(2026, 4, 1)


def iso(days_offset: int) -> str:
    return (BASE_DATE + timedelta(days=days_offset)).isoformat()


@dataclass(frozen=True)
class GovernmentContract:
    contractNumber: str
    contractingAgency: str
    contractTitle: str
    contractType: str
    primeContractor: str
    contractValue: float
    popStart: str
    popEnd: str
    cmmcLevelRequired: int
    cmmcCurrentStatus: str
    sprsScore: int
    lastSprsAffirmationDate: str
    nextAffirmationDue: str
    cuiPresent: bool
    fciPresent: bool
    contractDocumentRid: str
    overallComplianceScore: int
    status: str


@dataclass(frozen=True)
class ContractClause:
    clauseId: str
    clauseNumber: str
    clauseFamily: str
    clauseTitle: str
    obligationSummary: str
    evidenceRequired: str
    renewalFrequency: str
    isFlowDown: bool
    riskLevel: str


@dataclass(frozen=True)
class ComplianceObligation:
    obligationId: str
    contractNumber: str
    clauseId: str
    obligationText: str
    dueDate: str
    status: str
    evidenceFileRid: str
    assignedOwner: str
    lastReviewedDate: str
    notes: str


@dataclass(frozen=True)
class POAandM:
    poamId: str
    contractNumber: str
    obligationId: str
    vulnerability: str
    mitigationPlan: str
    targetCompletionDate: str
    actualCompletionDate: str
    status: str
    riskScore: int
    conditionalWindowExpiry: str


@dataclass(frozen=True)
class SubcontractorFlowdown:
    flowdownId: str
    contractNumber: str
    subcontractorName: str
    subcontractorSAMUEI: str
    cmmcLevelRequired: int
    flowdownClauses: str
    verificationStatus: str
    lastVerificationDate: str


CLAUSES: list[ContractClause] = [
    ContractClause("FAR-52.204-21", "52.204-21", "FAR", "Basic Safeguarding of Covered Contractor Information Systems", "Maintain basic safeguards for FCI on covered systems.", "System security plan, account controls, access logs, incident handling procedures.", "Continuous", True, "High"),
    ContractClause("FAR-52.204-23", "52.204-23", "FAR", "Prohibition on Contracting for Hardware, Software, and Services Developed or Provided by Kaspersky Lab and Other Covered Entities", "Prevent prohibited technology use in the performance environment.", "Approved software inventory, blocked application policy, attestation records.", "Continuous", False, "Medium"),
    ContractClause("DFARS-252.204-7012", "252.204-7012", "DFARS", "Safeguarding Covered Defense Information and Cyber Incident Reporting", "Protect CDI and report cyber incidents within required timelines.", "Incident response plan, SIEM records, boundary diagrams, reporting workflow.", "Continuous", True, "Critical"),
    ContractClause("DFARS-252.204-7019", "252.204-7019", "DFARS", "Notice of NIST SP 800-171 DoD Assessment Requirements", "Maintain and affirm a current NIST SP 800-171 assessment score in SPRS.", "Assessment package, SPRS affirmation evidence, SSP and POA&M.", "Annual", False, "Critical"),
    ContractClause("DFARS-252.204-7020", "252.204-7020", "DFARS", "NIST SP 800-171 DoD Assessment Requirements", "Provide DoD access and maintain assessment artifacts supporting SPRS scores.", "Assessment artifacts, evidence binder, enclave boundary documentation.", "Per-contract", False, "High"),
    ContractClause("DFARS-252.204-7021", "252.204-7021", "DFARS", "Cybersecurity Maturity Model Certification Requirements", "Maintain the required CMMC status throughout contract performance and flow down the requirement when applicable.", "C3PAO certificate, affirmation records, POA&M tracker, subcontractor notices.", "Continuous", True, "Critical"),
    ContractClause("DFARS-252.239-7010", "252.239-7010", "DFARS", "Cloud Computing Services", "Meet DoD cloud security and incident coordination conditions.", "Cloud architecture package, incident response contacts, authorization boundary records.", "Continuous", False, "High"),
    ContractClause("FAR-52.227-14", "52.227-14", "FAR", "Rights in Data - General", "Control and mark technical data rights correctly.", "Data rights matrix, marking procedures, delivery logs.", "Per-contract", False, "Medium"),
    ContractClause("FAR-52.203-13", "52.203-13", "FAR", "Contractor Code of Business Ethics and Conduct", "Maintain a business ethics program and internal controls.", "Code of conduct, hotline evidence, training logs, investigation process.", "Annual", False, "Medium"),
    ContractClause("FAR-52.219-8", "52.219-8", "FAR", "Utilization of Small Business Concerns", "Provide fair subcontracting opportunities to small businesses.", "Subcontracting outreach records, sourcing logs, policy statement.", "Per-contract", False, "Low"),
    ContractClause("FAR-52.222-50", "52.222-50", "FAR", "Combating Trafficking in Persons", "Prevent trafficking in persons in company operations and supply chain.", "Policy, training completion records, certifications.", "Annual", False, "High"),
    ContractClause("FAR-52.215-2", "52.215-2", "FAR", "Audit and Records - Negotiation", "Maintain records for audit and make them available when required.", "Retention schedule, audit log, document repository controls.", "Continuous", False, "Medium"),
    ContractClause("FAR-52.204-25", "52.204-25", "FAR", "Prohibition on Contracting for Certain Telecommunications and Video Surveillance Services or Equipment", "Restrict covered telecom equipment in performance environments.", "Asset inventory, supplier certifications, procurement controls.", "Continuous", False, "High"),
    ContractClause("DFARS-252.204-7008", "252.204-7008", "DFARS", "Compliance with Safeguarding Covered Defense Information Controls", "Represent implementation of required security controls for CDI.", "SSP, control implementation evidence, assessment crosswalk.", "Continuous", False, "High"),
    ContractClause("DFARS-252.204-7015", "252.204-7015", "DFARS", "Notice of Authorized Disclosure of Information for Litigation Support", "Manage litigation support disclosures under authorized procedures.", "Disclosure approval process, legal hold documentation.", "Per-contract", False, "Low"),
    ContractClause("DFARS-252.204-7018", "252.204-7018", "DFARS", "Prohibition on the Acquisition of Covered Defense Telecommunications Equipment or Services", "Prevent use of covered defense telecom equipment.", "Supply chain attestations, asset scans, procurement approvals.", "Continuous", False, "High"),
    ContractClause("DFARS-252.225-7048", "252.225-7048", "DFARS", "Export-Controlled Items", "Control export-restricted items and technical data.", "Export compliance policy, ITAR/EAR screening logs.", "Continuous", False, "High"),
    ContractClause("FAR-52.204-26", "52.204-26", "FAR", "Covered Telecommunications Equipment or Services-Representation", "Represent telecom compliance during proposal and performance.", "Representation records, supplier verification evidence.", "Per-contract", False, "Medium"),
    ContractClause("FAR-52.246-2", "52.246-2", "FAR", "Inspection of Supplies - Fixed-Price", "Maintain quality records supporting product conformity.", "Inspection plans, NCR logs, corrective actions.", "Continuous", False, "Medium"),
    ContractClause("CMMC-2.0-L2", "2.0 Level 2", "CMMC", "CMMC 2.0 Level 2 Practices", "Implement and sustain the 110 security requirements aligned to NIST SP 800-171.", "Certification report, SSP, POA&M, control evidence.", "Continuous", True, "Critical"),
]


def make_contracts() -> list[GovernmentContract]:
    return [
        GovernmentContract("HR0011-25-C-1001", "DARPA", "Autonomous Mission Planning Research", "Prime", "Helios Dynamic Systems", 12800000.0, iso(-120), iso(600), 1, "Final", 92, iso(-45), iso(320), False, True, "ri.mediaproxy.main.media-item.darpa-contract", 92, "Active"),
        GovernmentContract("W56HZV-25-D-0142", "Department of the Army", "Contested Logistics Sustainment Analytics", "IDIQ", "North Forge Logistics", 86400000.0, iso(-200), iso(730), 2, "Conditional", 61, iso(-340), iso(25), True, True, "ri.mediaproxy.main.media-item.army-contract", 61, "Active"),
        GovernmentContract("N00024-25-C-4418", "Department of the Navy", "Shipyard Cyber Resilience Subcontract", "Subcontract", "Mariner Defense Fabrication", 24300000.0, iso(-60), iso(500), 2, "Conditional", 38, iso(-400), iso(-35), True, True, "ri.mediaproxy.main.media-item.navy-contract", 38, "Active"),
        GovernmentContract("FA8750-25-F-9007", "Department of the Air Force", "Mission Software Modernization Platform", "BPA", "Skyline Federal Software", 45100000.0, iso(-150), iso(800), 3, "Final", 81, iso(-180), iso(185), True, True, "ri.mediaproxy.main.media-item.air-force-contract", 81, "Active"),
        GovernmentContract("70B06C25C0001007", "Department of Homeland Security", "Border Sensor Fusion Support", "Prime", "Sentinel Border Tech", 15700000.0, iso(-90), iso(540), 1, "Not Started", 55, iso(-290), iso(75), False, True, "ri.mediaproxy.main.media-item.dhs-contract", 55, "Active"),
    ]


def make_obligations() -> list[ComplianceObligation]:
    status_pattern = (
        ["Compliant"] * 12
        + ["At Risk"] * 9
        + ["Non-Compliant"] * 6
        + ["Pending Review"] * 3
    )
    contract_numbers = [
        "HR0011-25-C-1001",
        "W56HZV-25-D-0142",
        "N00024-25-C-4418",
        "FA8750-25-F-9007",
        "70B06C25C0001007",
    ]
    clause_ids = [clause.clauseId for clause in CLAUSES]
    owners = [
        "amy.chen@claraveil.local",
        "marco.rivera@claraveil.local",
        "ruth.kapoor@claraveil.local",
        "liam.soto@claraveil.local",
    ]

    obligations: list[ComplianceObligation] = []
    for index in range(30):
        contract_number = contract_numbers[index % len(contract_numbers)]
        clause_id = clause_ids[index % len(clause_ids)]
        status = status_pattern[index]
        due_offset = 10 + (index * 9)
        if contract_number == "N00024-25-C-4418" and status in {"At Risk", "Non-Compliant"}:
            due_offset = 5 + index
        obligations.append(
            ComplianceObligation(
                obligationId=f"OBL-{index + 1:03d}",
                contractNumber=contract_number,
                clauseId=clause_id,
                obligationText=f"Operational requirement for {clause_id} under contract {contract_number}.",
                dueDate=iso(due_offset),
                status=status,
                evidenceFileRid="" if status != "Compliant" else f"ri.mediaproxy.main.media-item.evidence-{index + 1:03d}",
                assignedOwner=owners[index % len(owners)],
                lastReviewedDate=iso(-(index % 20)),
                notes="Seeded demo obligation for ClaraVeil.",
            )
        )
    return obligations


def make_poams() -> list[POAandM]:
    navy_obligation_ids = ["OBL-003", "OBL-008", "OBL-013", "OBL-018", "OBL-023"]
    expiries = [iso(12), iso(26), iso(45), iso(70), iso(88)]
    statuses = ["Open", "Open", "Overdue", "In Progress", "Open"]
    risk_scores = [10, 9, 8, 7, 8]
    plans = [
        "1. Complete gap assessment. 2. Close identity and logging control gaps. 3. Submit evidence package to assessor.",
        "1. Update SSP. 2. Validate enclave scoping. 3. Obtain leadership affirmation.",
        "1. Re-run NIST assessment. 2. Affirm SPRS score. 3. Document remediation evidence.",
        "1. Harden cloud boundary. 2. Coordinate incident reporting path. 3. Validate with security team.",
        "1. Issue subcontract flowdown notices. 2. Collect sub attestations. 3. Record verification evidence.",
    ]
    vulnerabilities = [
        "Level 2 certification evidence is incomplete for controlled shipyard design systems.",
        "System security plan is stale and does not reflect the current enclave boundary.",
        "Annual SPRS affirmation is overdue and unsupported by current assessment artifacts.",
        "Cloud service handling CUI lacks finalized incident coordination documentation.",
        "Subcontractor flowdown verification package is incomplete for two fabrication vendors.",
    ]

    poams: list[POAandM] = []
    for index in range(5):
        poams.append(
            POAandM(
                poamId=f"POAM-NAVY-{index + 1}",
                contractNumber="N00024-25-C-4418",
                obligationId=navy_obligation_ids[index],
                vulnerability=vulnerabilities[index],
                mitigationPlan=plans[index],
                targetCompletionDate=iso(14 + index * 10),
                actualCompletionDate="",
                status=statuses[index],
                riskScore=risk_scores[index],
                conditionalWindowExpiry=expiries[index],
            )
        )
    return poams


def make_flowdowns() -> list[SubcontractorFlowdown]:
    return [
        SubcontractorFlowdown("FLOW-001", "W56HZV-25-D-0142", "Blue Ridge Sustainment LLC", "ABC123ARMY001", 2, "FAR-52.204-21,DFARS-252.204-7021", "Pending", iso(-14)),
        SubcontractorFlowdown("FLOW-002", "N00024-25-C-4418", "Atlantic Hull Systems", "NAVYSHIPYARD02", 2, "FAR-52.204-21,DFARS-252.204-7012,DFARS-252.204-7021", "Failed", iso(-6)),
        SubcontractorFlowdown("FLOW-003", "N00024-25-C-4418", "PierPoint Coatings", "NAVYCOATINGS3", 1, "FAR-52.204-21", "Pending", iso(-10)),
        SubcontractorFlowdown("FLOW-004", "FA8750-25-F-9007", "Vector Mission Apps", "AFSOFTWARE004", 3, "DFARS-252.204-7012,DFARS-252.204-7021,CMMC-2.0-L2", "Verified", iso(-20)),
        SubcontractorFlowdown("FLOW-005", "70B06C25C0001007", "BorderSight Sensors", "DHSBORDER005", 1, "FAR-52.204-21", "Verified", iso(-32)),
    ]


def generate_seed_payload() -> dict[str, list[dict[str, Any]]]:
    contracts = [asdict(item) for item in make_contracts()]
    clauses = [asdict(item) for item in CLAUSES]
    obligations = [asdict(item) for item in make_obligations()]
    poams = [asdict(item) for item in make_poams()]
    flowdowns = [asdict(item) for item in make_flowdowns()]
    return {
        "GovernmentContract": contracts,
        "ContractClause": clauses,
        "ComplianceObligation": obligations,
        "POAandM": poams,
        "SubcontractorFlowdown": flowdowns,
    }


def write_seed_files(output_dir: Path) -> dict[str, Path]:
    output_dir.mkdir(parents=True, exist_ok=True)
    payload = generate_seed_payload()
    written: dict[str, Path] = {}
    for object_type, records in payload.items():
        path = output_dir / f"{object_type}.json"
        path.write_text(json.dumps(records, indent=2), encoding="utf-8")
        written[object_type] = path
    summary_path = output_dir / "seed-summary.json"
    summary = {key: len(value) for key, value in payload.items()}
    summary_path.write_text(json.dumps(summary, indent=2), encoding="utf-8")
    written["summary"] = summary_path
    return written


def main() -> None:
    parser = argparse.ArgumentParser(description="Generate deterministic ClaraVeil seed data.")
    parser.add_argument("--output-dir", default="fixtures/generated", help="Directory for JSON seed output.")
    args = parser.parse_args()

    written = write_seed_files(Path(args.output_dir))
    print(json.dumps({key: str(value) for key, value in written.items()}, indent=2))


if __name__ == "__main__":
    main()

