# Revision Note — RN-BKT-1.22.0-20261201

**Version:** 1.22.0
**Date:** 2026-12-01
**Tool:** BKT
**Artifact:** FO-BKT-002 / SRD-BKT-002.101–.102
**Type:** Feature

---

## Summary

The backtest sector filter now uses the Rotation Map boxes. Each session, every sector is put in Leading, Improving, Weakening or Lagging against RSP (same numbers as the Dashboard map, on the previous day's closes). The user ticks which boxes longs and shorts may trade in; defaults are longs Leading + Improving, shorts Lagging + Weakening. This replaces Top N, period and Must beat RSP. Saved plans with the old setting load with the default boxes.

## Modified Files

| MD ID | File | Change |
|---|---|---|
| MD-BKT-002.093.M16 | `us_swing/src/us_swing/backtest/steps/sectors.py` | Boxes per session instead of Top N ranking |
| MD-BKT-002.001.M01 | `us_swing/src/us_swing/backtest/spec.py` | `SectorFilterSpec.longs/shorts`, `QUADRANTS`, validation |
| MD-GUI-048.002.M02 | `us_swing/src/us_swing/core/market_breadth.py` | `quadrant()` shared rule |
| MD-BKT-002.008.M05 | `us_swing/src/us_swing/backtest/service.py` | comment only |

## Requirements Addressed

| SRD ID | Description | Status |
|---|---|---|
| SRD-BKT-002.101 | Sector filter by Rotation Map box | Implemented |
| SRD-BKT-002.102 | Plan holds ticked boxes per side | Implemented |

## Tests

UT-BKT-002.101.M16.T01–T03 and UT-BKT-002.102.M01.T01 added, Pass; .093.M16.T01/T03 updated; .093.M16.T02 and .094.M01.T01 retired. Backtest, market breadth and MCP suites: 234 pass. ruff and mypy --strict clean for changed files.
