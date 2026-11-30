# Revision Note — RN-GUI-2.13.0-20261129

**Version:** 2.13.0
**Date:** 2026-11-29
**Tool:** GUI
**Artifact:** FO-GUI-026 / SRD-GUI-026.014
**Type:** Feature

---

## Summary

Charts Inspector Key Levels now show the major price levels from all loaded bars, instead of the three nearest small swings from the last 120 bars. A level is a zigzag turn where the price moved back at least 4 average true ranges; turns within 1.5 average true ranges are merged into one level. Every level above and below the last close is listed and can be drawn on the chart. At a new high, Above shows "—".

---

## Modified Files

| MD ID | File | Change |
|---|---|---|
| MD-GUI-026.005.M03 | `us_swing/src/us_swing/gui/chart_inspector.py` | `key_levels()` uses zigzag turns merged by ATR; level labels wrap (SRD-GUI-026.014) |

---

## Requirements Addressed

| SRD ID | Description | Status |
|---|---|---|
| SRD-GUI-026.014 | Key Levels list every major level in the loaded bars; supersedes the minor-swing rule of SRD-GUI-026.009 | Implemented |

---

## Tests

| UT ID | Result |
|---|---|
| UT-GUI-026.014.M03.T01 | Pass |
| UT-GUI-026.014.M03.T02 | Pass |
| UT-GUI-026.014.M03.T03 | Pass |

UT-GUI-026.009.M03.T01–T02 are replaced by these. All 91 chart GUI tests pass.

---

## Check

For A (Agilent), 500 daily bars ending 2026-11-27, close 180.05: Above —; Below 163.75, 157.06, 141.17, 131.62, 125.01, 109.67, 96.43. The levels the user drew by hand were 160, 153, 143, 130, 110 and 96.
