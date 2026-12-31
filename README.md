# ClaraVeil

A Python project driven by fixtures, with small tools that check consent record expiry and export package completeness, plus an external dashboard app.

## What it does
- tools/consent_expiry.py checks consent records and reports which ones are expired or close to expiring
- tools/dsr_sla.py tracks GDPR Art. 15/20 30-day (and 60-day extended) DSR deadlines and flags overdue/escalate items
- tools/export_check.py checks an export package and reports which required sections are missing
- tools/reminders.py supports the same record checks
- Fixtures under fixtures/ drive the checks and the tests
- apps/external-dashboard holds a separate dashboard app

## Who it is for
Developers working with the fixture data and record checks in this repo.

## Status
In development. Not deployed yet, so there is no live demo.

## Tech stack
Python, driven by fixtures. There is no database, no auth, and no AI wiring in this repo. The one declared Python dependency is PyPDF2.

## Getting started
Generate the sample fixture data:

```sh
python scripts/seed_data.py --output-dir fixtures/generated
```

Run the utility test suite (including `tools/reminders.py` overdue filtering and negative lead-day guards):

```sh
python3 -B -m unittest discover -s tests
```
