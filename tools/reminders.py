
"""Privacy notice review reminders."""
from datetime import date, timedelta
def review_due(review_date, today, lead_days=30):
    return today >= review_date - timedelta(days=lead_days) and today <= review_date
def days_until(review_date, today): return (review_date-today).days
def due_notices(notices, today, lead_days=30):
    return [n for n in notices if review_due(n["review_date"], today, lead_days)]
