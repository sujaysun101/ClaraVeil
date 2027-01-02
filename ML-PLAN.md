# ML-PLAN: `ClaraVeil` *(Companion Hub: `DocumentComplianceML`)*

**Updated:** `2027-01-02` | **Status:** `planned` | **`production_ready`: `false`**

## 1. Honest ML Task
Extract consent expiration dates, legal-basis clauses, and candidate PII entities from privacy policies and export packages. Legal-hold enforcement, 30-day DSR SLA counting, and retention purge eligibility stay strictly deterministic in Python.

## 2. Placement & Data
- **Companion repo:** `DocumentComplianceML` (shared with `Aegis`, `ClauseQueue`, `Ombud`, `Cato`).
- **Data:** Public privacy notices + **synthetic consent records strictly labeled synthetic**.

## 3. Pre-Committed Eval Bar
| Metric | Threshold |
|---|---|
| PII entity recall (held-out) | `>= 0.96` |
| Legal-hold override errors | `0%` (deterministic guard blocks purge) |

## 4. Cloud GPU Budget
- **Approved tier:** **`$0` free tier only** (**Google Colab free GPU** / Kaggle / Lightning AI free tier).
- **Estimated cost:** `$0.00` | **Actual cost:** `$0.00`.
