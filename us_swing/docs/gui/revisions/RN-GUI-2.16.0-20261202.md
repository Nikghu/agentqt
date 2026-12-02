# Revision Note — RN-GUI-2.16.0-20261202

**Version:** 2.16.0
**Date:** 2026-12-02
**Tool:** GUI
**Artifact:** FO-GUI-031 / SRD-GUI-031.100
**Type:** Feature

---

## Summary

The backtest Sector filter card now has two tabs: Map boxes (the Longs / Shorts box grid) and Top sectors (Top N, Period, Must beat RSP). The tick box reads "Only trade in the sectors picked below". Report details show "Top 3 · 3M · beats RSP" for Top sectors, and skip chips read "Sector not picked (long)" and "(short)" for both ways. Also in this branch: the backtest From date starts at the first saved Backtest Data day (SRD-GUI-031.087, v2.150.1).

## Modified Files

| MD ID | File | Change |
|---|---|---|
| MD-GUI-031.002.M02 | `us_swing/src/us_swing/gui/backtest_builder.py` | Tabs, Top sectors page, load / plan / summary; From = first saved day |
| MD-GUI-031.055.M09 | `us_swing/src/us_swing/gui/backtest_reports.py` | Top sectors details text |
| MD-GUI-031.040.M04 | `us_swing/src/us_swing/gui/backtest_report_view.py` | Chip text |

## Requirements Addressed

| SRD ID | Description | Status |
|---|---|---|
| SRD-GUI-031.100 | Sector filter tabs Map boxes / Top sectors | Implemented |
| SRD-GUI-031.087 | Untouched From is the first saved day | Implemented |

## Tests

UT-GUI-031.100.M02.T01 and UT-GUI-031.100.M09.T01 added, Pass; UT-GUI-031.093.M04.T01 chip text updated; UT-GUI-031.087.M02.T01 updated. ruff and mypy --strict clean for changed files.
