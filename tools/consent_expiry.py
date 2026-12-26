"""Consent record expiry checker."""
from dataclasses import dataclass
from datetime import date

@dataclass
class ConsentRecord:
    subject: str
    granted_on: date
    valid_days: int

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
    due = [r for r in records if 0 <= days_until_expiry(r, today) <= window_days]
    return sorted(due, key=lambda r: days_until_expiry(r, today))
