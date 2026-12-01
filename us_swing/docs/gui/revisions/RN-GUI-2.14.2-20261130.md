# Revision Note — RN-GUI-2.14.2-20261130

**Version:** 2.14.2
**Date:** 2026-11-30
**Tool:** GUI (Backtest report)
**Artifact:** FO-GUI-031 / SRD-GUI-031.079
**Type:** Bugfix (ISS-GUI-0025)

---

## Summary

A backtest with 0 trades crashed the report with "cannot convert float NaN to integer": the Win rate note rounded an unknown win count before the blank-note check ran. The note is now blank when the win count is unknown.

## Modified Files

| MD ID | File | Change |
|---|---|---|
| MD-GUI-031.040.M04 | `us_swing/src/us_swing/gui/backtest_report_view.py` | `kpi_notes()` checks the win count before rounding |

## Tests

UT-GUI-031.079.M04.T03 added (fails before the fix), Pass. Report view suite: 21 pass. ruff and mypy --strict clean.
