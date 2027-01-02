"""Dry-run GDPR data retention & purge planner for ClaraVeil (never deletes records directly)."""

from __future__ import annotations

from dataclasses import dataclass
from datetime import date, timedelta


@dataclass(frozen=True)
class RetentionRecord:
    record_id: str
    category: str
    created_on: date
    legal_hold: bool = False


def plan_purge(
    records: list[RetentionRecord],
    retention_days_by_category: dict[str, int],
    as_of: date,
) -> dict[str, list[str]]:
    """Classify records into purge_eligible, retained, and legal_hold_protected (dry-run only)."""
    purge_eligible: list[str] = []
    retained: list[str] = []
    held: list[str] = []
    for r in records:
        if r.legal_hold:
            held.append(r.record_id)
            continue
        max_days = retention_days_by_category.get(r.category)
        if max_days is None:
            retained.append(r.record_id)
            continue
        if max_days <= 0:
            raise ValueError(f"retention days must be positive for category {r.category!r}")
        if r.created_on + timedelta(days=max_days) < as_of:
            purge_eligible.append(r.record_id)
        else:
            retained.append(r.record_id)
    return {"purge_eligible": purge_eligible, "retained": retained, "legal_hold_protected": held}
