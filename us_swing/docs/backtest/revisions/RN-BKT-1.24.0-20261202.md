# Revision Note — RN-BKT-1.24.0-20261202

**Version:** 1.24.0
**Date:** 2026-12-02
**Tool:** BKT
**Artifact:** FO-BKT-002 / SRD-BKT-002.104
**Type:** Feature

---

## Summary

The run-level sector filter is removed from backtests; sector choices are now screener rules (RN-SCR-2.15.0-20261202). Step 1 replays them with saved RSP and sector ETF daily bars up to each day and each stock's sector, and refuses with the missing names when RSP or an ETF has no saved data. Step 3 no longer skips by sector. Old saved plans keep their setting only so Report details can show it.

## Modified Files

| MD ID | File | Change |
|---|---|---|
| MD-BKT-002.010.M07 | `us_swing/src/us_swing/backtest/steps/stocks.py` | `needs_sectors()`, `missing_sector_data()`, ETF bars in the day window, `sectors` passed on |
| MD-BKT-002.008.M05 | `us_swing/src/us_swing/backtest/service.py` | Sector gates removed; sectors to Step 1; ETFs in the data check |
| MD-BKT-002.030.M12 | `us_swing/src/us_swing/backtest/steps/portfolio.py` | Sector skips removed |
| MD-BKT-002.001.M01 | `us_swing/src/us_swing/backtest/spec.py` | Sector filter read only, no validation |
| MD-BKT-002.093.M16 | `us_swing/src/us_swing/backtest/steps/sectors.py` | Deleted |

## Requirements Addressed

| SRD ID | Description | Status |
|---|---|---|
| SRD-BKT-002.104 | Replay screener sector rules; run filter retired | Implemented |

## Tests

UT-BKT-002.104.M07.T01–T02, .104.M05.T01, .104.M01.T01 added, Pass; 15 sector filter rows retired. Backtest suite 208 pass on its own. Running screener and backtest suites in one session fails 9 Step 1 tests with an empty screener registry; the same happens without this change (test order issue, TODO T287).
