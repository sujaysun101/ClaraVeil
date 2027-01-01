"""GDPR Art. 15/20 30-day DSR response SLA tracker and escalation classifier."""
from __future__ import annotations

from dataclasses import dataclass
from datetime import date, timedelta
from typing import Iterable

STATUTORY_DAYS = 30
MAX_EXTENSION_DAYS = 60


@dataclass(frozen=True)
class DsrTicket:
    ticket_id: str
    received_on: date
    subject_id: str
    completed: bool = False
    extended: bool = False


def due_date(ticket: DsrTicket) -> date:
    days = STATUTORY_DAYS + (MAX_EXTENSION_DAYS if ticket.extended else 0)
    return ticket.received_on + timedelta(days=days)


def classify_sla(ticket: DsrTicket, as_of: date, warn_days: int = 5) -> dict:
    if warn_days < 0:
        raise ValueError("warn_days must be non-negative")
    deadline = due_date(ticket)
    remaining = (deadline - as_of).days
    if ticket.completed:
        status = "completed"
    elif remaining < 0:
        status = "overdue"
    elif remaining <= warn_days:
        status = "escalate"
    else:
        status = "on_track"
    return {
        "ticket_id": ticket.ticket_id,
        "subject_id": ticket.subject_id,
        "due_date": deadline.isoformat(),
        "days_remaining": remaining,
        "extended": ticket.extended,
        "status": status,
    }


def summarize_queue(tickets: Iterable[DsrTicket], as_of: date, warn_days: int = 5) -> dict:
    items = [classify_sla(t, as_of=as_of, warn_days=warn_days) for t in tickets]
    counts = {"completed": 0, "overdue": 0, "escalate": 0, "on_track": 0}
    for row in items:
        counts[row["status"]] += 1
    return {"as_of": as_of.isoformat(), "counts": counts, "items": items}
