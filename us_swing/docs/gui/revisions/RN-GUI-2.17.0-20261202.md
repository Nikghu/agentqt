# Revision Note — RN-GUI-2.17.0-20261202

**Version:** 2.17.0
**Date:** 2026-12-02
**Tool:** GUI
**Artifact:** FO-GUI-031 / SRD-GUI-031.101
**Type:** Feature

---

## Summary

The Sector filter card (Map boxes / Top sectors) is removed from the backtest setup Stocks page to keep the setup simple; sector choices are now screener rules. Report details still show an old run's sector filter setting.

## Modified Files

| MD ID | File | Change |
|---|---|---|
| MD-GUI-031.002.M02 | `us_swing/src/us_swing/gui/backtest_builder.py` | Card, tabs and summary part removed |

## Requirements Addressed

| SRD ID | Description | Status |
|---|---|---|
| SRD-GUI-031.101 | No Sector filter card in the backtest setup | Implemented |

## Tests

UT-GUI-031.101.M02.T01 added, Pass; UT-GUI-031.098.M02.T01 and .100.M02.T01 retired.
