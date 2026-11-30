# Revision Note — RN-BKT-1.21.0-20261130

**Version:** 1.21.0
**Date:** 2026-11-30
**Tool:** BKT (+ screener error text, GUI download plan)
**Artifact:** FO-BKT-001 / SRD-BKT-001.021, FO-BKT-002 / SRD-BKT-002.100
**Type:** Bugfix (ISS-BKT-0006)

---

## Summary

RS-rule backtests from early 2019 stopped in Step 1 because SPY daily candles began only on 2019-09-23 and a wrong SPY floor (2024-01-02) blocked the backfill. Daily-only symbols now ignore floors, stocks trading before the start keep no floor, and an RS-rule run is refused up front with SPY's first date and a plain message.

---

## Modified Files

| MD ID | File | Change |
|---|---|---|
| MD-BKT-001.021.M04 | `us_swing/src/us_swing/backtest/downloader.py` | `_update_floor()` saves no floor when the first trade date is on or before the job start |
| MD-BKT-001.021.M03 | `us_swing/src/us_swing/backtest/planner.py` | `plan()` ignores floors for SPY, RSP and sector ETFs |
| MD-BKT-002.100.M07 | `us_swing/src/us_swing/backtest/steps/stocks.py` | `benchmark_start()` replaces `has_benchmark()`; `refusals()` checks SPY covers the start |
| MD-BKT-002.008.M05 | `us_swing/src/us_swing/backtest/service.py` | Data check uses `benchmark_start()` |
| MD-GUI-030.014.M02 | `us_swing/src/us_swing/gui/app_service.py` | Plan drops an old floor when the first trade date is on or before the start |
| MD-SCR-002.001.M04 | `us_swing/src/us_swing/screener/screeners/indicator.py` | Plain missing-SPY message |

---

## Requirements Addressed

| SRD ID | Description | Status |
|---|---|---|
| SRD-BKT-001.021 | No wrong floors for daily-only symbols or stocks trading at the start | Implemented |
| SRD-BKT-002.100 | RS rule refused when SPY starts on or after the start date | Implemented |

---

## Tests

UT-BKT-001.021.M03.T01, UT-BKT-001.021.M04.T01, UT-BKT-002.100.M07.T01–T02, UT-GUI-030.014.M02.T03 added, Pass. Backtest, screener and MCP backtest suites: 241 pass; app service backtest: 14 pass. ruff clean; mypy --strict clean for changed backtest files.

## User action

Rerun the 02-01-2019 RS-rule backtest; Download once with TWS on to refill ODFL (TODO T279).
