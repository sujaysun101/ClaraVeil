"""Consent record expiry checker."""
from dataclasses import dataclass
from datetime import date

@dataclass
class ConsentRecord:
    subject: str
    granted_on: date
    valid_days: int

    def __post_init__(self):
        if self.valid_days < 0:
            raise ValueError("valid_days must be non-negative")

    @property
    def expires_on(self):
        from datetime import timedelta
        return self.granted_on + timedelta(days=self.valid_days)

def days_until_expiry(record, today):
    """Days until consent lapses; negative means already expired."""
    return (record.expires_on - today).days

def is_expired(record, today):
    return days_until_expiry(record, today) < 0

def expired_records(records, today):
    """Expired records, most overdue first."""
    expired = [r for r in records if is_expired(r, today)]
    return sorted(expired, key=lambda r: days_until_expiry(r, today))

def expiring_within(records, today, window_days=30):
    """Records expiring within window_days (and not yet expired), soonest first."""
    if window_days < 0:
        raise ValueError("window_days must be non-negative")
    due = [r for r in records if 0 <= days_until_expiry(r, today) <= window_days]
    return sorted(due, key=lambda r: days_until_expiry(r, today))

def expiry_summary(records, today, window_days=30):
    """Return counts of expired, expiring_soon, active, and total records."""
    expired = expired_records(records, today)
    expiring = expiring_within(records, today, window_days=window_days)
    active = len(records) - len(expired) - len(expiring)
    return {
        "expired": len(expired),
        "expiring_soon": len(expiring),
        "active": active,
        "total": len(records),
    }
