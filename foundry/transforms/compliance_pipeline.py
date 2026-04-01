from __future__ import annotations

import hashlib
from dataclasses import dataclass
from datetime import date, datetime, timedelta, timezone
from typing import Any, Iterable


UTC = timezone.utc
PENDING_REVIEW = "Pending Review"


@dataclass(frozen=True)
class ExtractedClause:
    clauseNumber: str
    clauseTitle: str
    obligationText: str
    dueDate: str | None
    hasFlowdown: bool
    sourceDocumentRid: str | None = None
    contractNumber: str | None = None


def utc_today() -> date:
    return datetime.now(UTC).date()


def parse_iso_date(value: str | None) -> str | None:
    if not value:
        return None
    value = value.strip()
    for fmt in ("%Y-%m-%d", "%m/%d/%Y", "%B %d, %Y"):
        try:
            return datetime.strptime(value, fmt).date().isoformat()
        except ValueError:
            continue
    return None


def normalize_clause_number(raw: str) -> str:
    compact = " ".join(raw.replace("(", " ").replace(")", " ").replace("_", " ").split()).upper()
    if compact.startswith("DFARS"):
        number = compact.replace("DFARS", "", 1).strip()
        return f"DFARS-{number}"
    if compact.startswith("FAR"):
        number = compact.replace("FAR", "", 1).strip()
        return f"FAR-{number}"
    if compact.startswith("CMMC"):
        number = compact.replace("CMMC", "", 1).strip()
        return f"CMMC-{number}"
    return compact.replace(" ", "-")


def derive_next_affirmation_due(last_affirmation_date: str | None) -> str | None:
    if not last_affirmation_date:
        return None
    affirmed = datetime.strptime(last_affirmation_date, "%Y-%m-%d").date()
    return (affirmed + timedelta(days=365)).isoformat()


def compute_overall_compliance_score(obligations: Iterable[dict[str, Any]]) -> int:
    obligations = list(obligations)
    if not obligations:
        return 0
    compliant_count = sum(1 for item in obligations if item.get("status") == "Compliant")
    return round((compliant_count / len(obligations)) * 100)


def obligation_id(contract_number: str, clause_id: str, obligation_text: str) -> str:
    digest = hashlib.sha256(f"{contract_number}|{clause_id}|{obligation_text}".encode("utf-8")).hexdigest()
    return f"OBL-{digest[:12].upper()}"


def build_obligation(
    contract_number: str,
    clause_lookup: dict[str, dict[str, Any]],
    extracted_clause: ExtractedClause,
    assigned_owner: str = "compliance@claraveil.local",
) -> dict[str, Any]:
    clause_id = normalize_clause_number(extracted_clause.clauseNumber)
    clause = clause_lookup.get(clause_id, {})
    due_date = parse_iso_date(extracted_clause.dueDate)
    return {
        "obligationId": obligation_id(contract_number, clause_id, extracted_clause.obligationText),
        "contractNumber": contract_number,
        "clauseId": clause_id,
        "obligationText": extracted_clause.obligationText,
        "dueDate": due_date,
        "status": PENDING_REVIEW,
        "evidenceFileRid": "",
        "assignedOwner": assigned_owner,
        "lastReviewedDate": utc_today().isoformat(),
        "notes": f"Pending review from extracted clause '{clause.get('clauseTitle', extracted_clause.clauseTitle)}'.",
    }


def stage_obligations(
    contract_number: str,
    extracted_rows: Iterable[dict[str, Any]],
    clause_lookup: dict[str, dict[str, Any]],
) -> list[dict[str, Any]]:
    obligations: list[dict[str, Any]] = []
    for row in extracted_rows:
        extracted = ExtractedClause(
            clauseNumber=row["clauseNumber"],
            clauseTitle=row["clauseTitle"],
            obligationText=row["obligationText"],
            dueDate=row.get("dueDate"),
            hasFlowdown=bool(row.get("hasFlowdown")),
            sourceDocumentRid=row.get("sourceDocumentRid"),
            contractNumber=contract_number,
        )
        obligations.append(build_obligation(contract_number, clause_lookup, extracted))
    return obligations


def build_contract_update(contract: dict[str, Any], obligations: Iterable[dict[str, Any]]) -> dict[str, Any]:
    updated = dict(contract)
    updated["overallComplianceScore"] = compute_overall_compliance_score(obligations)
    updated["nextAffirmationDue"] = derive_next_affirmation_due(contract.get("lastSprsAffirmationDate"))
    return updated


def build_writeback_payload(
    contract: dict[str, Any],
    extracted_rows: Iterable[dict[str, Any]],
    clause_lookup: dict[str, dict[str, Any]],
) -> dict[str, Any]:
    obligations = stage_obligations(contract["contractNumber"], extracted_rows, clause_lookup)
    updated_contract = build_contract_update(contract, obligations)
    return {
        "GovernmentContract": [updated_contract],
        "ComplianceObligation": obligations,
    }

