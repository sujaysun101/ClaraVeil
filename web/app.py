"""Zero-TS Python HTML dashboard renderer for ClaraVeil GDPR consent expiry & DSR SLA status."""

from __future__ import annotations

import html


def render_compliance_dashboard(
    overdue_consents: int,
    expiring_soon_consents: int,
    active_consents: int,
    overdue_dsrs: int,
) -> str:
    for val in (overdue_consents, expiring_soon_consents, active_consents, overdue_dsrs):
        if val < 0:
            raise ValueError("dashboard counts must be non-negative")
    status = "ACTION REQUIRED" if (overdue_consents > 0 or overdue_dsrs > 0) else "HEALTHY"
    return f"""<!doctype html>
<html lang="en">
<head>
  <meta charset="utf-8" />
  <title>ClaraVeil — GDPR Compliance Desk</title>
  <style>
    body {{ font-family: ui-sans-serif, system-ui, sans-serif; max-width: 820px; margin: 2rem auto; padding: 0 1.25rem; background: #f8fafc; color: #0f172a; }}
    .grid {{ display: grid; grid-template-columns: repeat(4, 1fr); gap: .75rem; }}
    .card {{ background: #fff; border: 1px solid #e2e8f0; padding: 1rem; }}
    small {{ text-transform: uppercase; color: #64748b; font-size: .72rem; display: block; }}
    strong {{ font-size: 1.4rem; }}
  </style>
</head>
<body>
  <h1>ClaraVeil Compliance Desk</h1>
  <p>Status: <strong>{html.escape(status)}</strong></p>
  <section class="grid">
    <div class="card"><small>Overdue Consents</small><strong>{overdue_consents}</strong></div>
    <div class="card"><small>Expiring Soon</small><strong>{expiring_soon_consents}</strong></div>
    <div class="card"><small>Active Consents</small><strong>{active_consents}</strong></div>
    <div class="card"><small>Overdue DSRs</small><strong>{overdue_dsrs}</strong></div>
  </section>
</body>
</html>"""
