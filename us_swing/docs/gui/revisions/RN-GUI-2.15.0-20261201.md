# Revision Note — RN-GUI-2.15.0-20261201

**Version:** 2.15.0
**Date:** 2026-12-01
**Tool:** GUI
**Artifact:** FO-GUI-031 / SRD-GUI-031.098–.099
**Type:** Feature

---

## Summary

Backtest setup, Stocks page: the Leading sectors card is now "Sector filter". After ticking "Only trade in the sector boxes ticked below", the user picks Rotation Map boxes (Leading, Improving, Weakening, Lagging, in the map's colours) for Longs and for Shorts. Top sectors, Period and the RSP tick box are gone. Report details show the picked boxes; skip chips read "Sector box not picked (long/short)".

## Modified Files

| MD ID | File | Change |
|---|---|---|
| MD-GUI-031.002.M02 | `us_swing/src/us_swing/gui/backtest_builder.py` | Box grid, `_picked()`, load / plan |
| MD-GUI-031.055.M09 | `us_swing/src/us_swing/gui/backtest_reports.py` | "Sector filter" detail row, `box_names()` |
| MD-GUI-031.040.M04 | `us_swing/src/us_swing/gui/backtest_report_view.py` | Skip chip names |

## Requirements Addressed

| SRD ID | Description | Status |
|---|---|---|
| SRD-GUI-031.098 | Sector box grid card | Implemented |
| SRD-GUI-031.099 | Details and chip text | Implemented |

## Tests

UT-GUI-031.098.M02.T01, UT-GUI-031.099.M09.T01 added, Pass; .093.M04.T01 updated. Setup, reports and report view tests pass (`test_run_from_window` crashes Qt with or without this change while the app is open). ruff and mypy --strict clean.
