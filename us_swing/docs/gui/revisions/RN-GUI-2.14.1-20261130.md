# Revision Note — RN-GUI-2.14.1-20261130

**Version:** 2.14.1
**Date:** 2026-11-30
**Tool:** GUI
**Artifact:** FO-GUI-048 / SRD-GUI-048.007–.008
**Type:** Bugfix

---

## Summary

The Breadth Heat Calendar showed a date only every 10 columns, so the user could not tell the date of each column. It now shows the day number under every column and the month name under the first session of each month. Narrow windows show every 2nd or 5th day.

The Sector Rotation chip is removed from the Trading page's right tile, because the Market page already shows the sector bars. The Rotation Map's Play text button is now a play / pause icon button.

---

## Modified Files

| MD ID | File | Change |
|---|---|---|
| MD-GUI-048.002.M03 | `us_swing/src/us_swing/gui/market_page.py` | `axis_labels()`; two-line date row under the calendar (SRD-GUI-048.007); Play icon button |
| MD-GUI-048.001.M01 | `us_swing/src/us_swing/gui/dashboard_panel.py` | Sector Rotation chip, range chips and refresh removed from the Trading right tile (SRD-GUI-048.008) |

---

## Requirements Addressed

| SRD ID | Description | Status |
|---|---|---|
| SRD-GUI-048.007 | Day number under every calendar column, month at its first session | Implemented |
| SRD-GUI-048.008 | Trading right tile shows only Market Watch and Strategy P&L | Implemented |

---

## Tests

UT-GUI-048.007.M03.T01 and UT-GUI-048.008.M01.T01 pass; UT-GUI-025.021.M02.T01 is removed. 64 Market page, Dashboard and sector tests pass.
