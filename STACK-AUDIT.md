# STACK-AUDIT: `ClaraVeil`

**Audited:** `2027-01-02` | **Default Branch:** `main` | **Language #1:** **Python**

## Nine Workstream Audit

| Workstream | Current State (Verified) | Gaps / Action |
|---|---|---|
| **Frontend** | Side-by-side zero-TS Python HTML compliance dashboard (`web/app.py`) | Wire live Postgres counts |
| **Backend / API** | Python 3.13 privacy/GDPR utilities (`tools/`: consent expiry, DSR 30-day SLA, retention purge planner) | Wrap FastAPI endpoints for Railway |
| **Database** | PostgreSQL 17 GDPR/DSR/audit schema | Wire Aiven `portfolio-pg` (`free-1-1gb`) + `portfolio-valkey` |
| **Auth** | FastAPI OAuth2 / JWT target | End-to-end RBAC smoke test |
| **Cloud / Hosting** | Non-root `Dockerfile`, compose, Terraform `infra/main.tf`, `k6_smoke.js` | Wire Sentry + Grafana scrape |
| **AI / ML** | Companion hub **`DocumentComplianceML`** (PII & consent-clause extraction) | Share citation-extraction pipeline with `ClauseQueue` & `Ombud` |
| **Hardware / Firmware** | Not applicable | Software-only privacy ops |
| **CI / CD & Tests** | `.github/workflows/ci.yml` + `tests/` (**33/33+ OK**) | Maintain zero-skip CI |
| **Repo Hygiene** | `.env.example` present, zero tracked `.env*` | Clean |
