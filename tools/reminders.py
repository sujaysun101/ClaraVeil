
"""Privacy notice review reminders."""
from datetime import date, timedelta


def review_due(review_date, today, lead_days=30, include_overdue=False):
    if lead_days < 0:
        raise ValueError("lead_days must be non-negative")
    window_start = review_date - timedelta(days=lead_days)
    if include_overdue:
        return today >= window_start
    return window_start <= today <= review_date


def days_until(review_date, today):
    return (review_date - today).days


def due_notices(notices, today, lead_days=30, include_overdue=False):
    return [
        n
        for n in notices
        if review_due(n["review_date"], today, lead_days, include_overdue=include_overdue)
    ]


def overdue_notices(notices, today):
    return [n for n in notices if n["review_date"] < today]
