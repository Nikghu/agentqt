# Revision Note — RN-BKT-1.23.0-20261202

**Version:** 1.23.0
**Date:** 2026-12-02
**Tool:** BKT
**Artifact:** FO-BKT-002 / SRD-BKT-002.103
**Type:** Feature

---

## Summary

The old Top sectors rule is back as a second way next to the Rotation Map boxes. Top sectors ranks the 11 sector ETFs against RSP over 1W, 1M or 3M on the previous day's closes; longs may enter the top N, shorts the bottom N, and Must beat RSP keeps longs above RSP and shorts below it. The user found the box rule gave weaker results (more trades) than the old Top 3 · 3M run. Old saved runs now load as Top sectors with their own values instead of the default boxes.

## Modified Files

| MD ID | File | Change |
|---|---|---|
| MD-BKT-002.093.M16 | `us_swing/src/us_swing/backtest/steps/sectors.py` | `_top_gates()` restored; `sector_gates()` picks by method |
| MD-BKT-002.001.M01 | `us_swing/src/us_swing/backtest/spec.py` | `SectorFilterSpec.method/top_n/range/beat_benchmark`, `SECTOR_METHODS`, `SECTOR_RANGES`, checks per method |
| MD-BKT-002.008.M05 | `us_swing/src/us_swing/backtest/service.py` | comment only |

## Requirements Addressed

| SRD ID | Description | Status |
|---|---|---|
| SRD-BKT-002.103 | Sector filter by Map boxes or Top sectors | Implemented |

## Tests

UT-BKT-002.103.M16.T01–T02 and UT-BKT-002.103.M01.T01 added, Pass; UT-BKT-002.102.M01.T01 trimmed. Backtest, market breadth and backtest GUI suites: 306 pass (`test_run_from_window` left out; it crashes Qt while the app is open). ruff and mypy --strict clean for changed files.
