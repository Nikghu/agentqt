# Revision Note — RN-GUI-2.14.1-20261130

**Version:** 2.14.1
**Date:** 2026-11-30
**Tool:** GUI
**Artifact:** FO-GUI-048 / SRD-GUI-048.007
**Type:** Bugfix

---

## Summary

The Breadth Heat Calendar showed a date only every 10 columns, so the user could not tell the date of each column. It now shows the day number under every column and the month name under the first session of each month. Narrow windows show every 2nd or 5th day.

---

## Modified Files

| MD ID | File | Change |
|---|---|---|
| MD-GUI-048.002.M03 | `us_swing/src/us_swing/gui/market_page.py` | `axis_labels()`; two-line date row under the calendar (SRD-GUI-048.007) |

---

## Requirements Addressed

| SRD ID | Description | Status |
|---|---|---|
| SRD-GUI-048.007 | Day number under every calendar column, month at its first session | Implemented |

---

## Tests

UT-GUI-048.007.M03.T01 passes, and all 8 Market page tests pass.
