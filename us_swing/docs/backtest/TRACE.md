# Traceability Matrix — Backtest Module (BKT)

**Document ID:** TRACE-BKT
**Version:** 1.0.1
**Project:** US Swing Trading System
**Last Updated:** 2026-11-28 (RN-BKT-1.19.0-20261128: SRD-BKT-002.098–.099 Grow with P&L (closed trades only); ISS-BKT-0004 Step 3 memory fix (no SRD change). Earlier: RN-BKT-1.17.0-20261127: SRD-BKT-002.089–.090 HTML Entry and Exit rows and red shade; SRD-BKT-002.091 Step 1 days from the run stocks; SRD-BKT-001.019 SPY, RSP and sector ETFs first. Earlier: RN-BKT-1.15.0-20261125: SRD-BKT-001.018 RSP and sector ETF daily data. Earlier: RN-BKT-1.14.1-20261123: SRD-BKT-002.088 run range from the settings start to the latest data day (reopened 2026-11-22). Earlier: RN-BKT-1.14.0-20261122: 3m gap days asked again, ISS-BKT-0003. Earlier: SRD-BKT-002.083–.084 HTML report, ISS-BKT-0001)

---

## Forward Traceability: FO → SRD → DD → MD → UTCD

| FO ID | SRD ID | DD ID | MD ID | UTCD IDs | Code File | Status | RN |
|---|---|---|---|---|---|---|---|
| FO-BKT-001 | SRD-BKT-001.001–.014 | DD-BKT-001.001.D01 | MD-BKT-001.001.M01, .004.M02, .005.M03, .006.M04, .009.M05 | UT-BKT-001.* (33 tests, Pass) | `backtest/store.py`, `backtest/settings.py`, `backtest/planner.py`, `backtest/downloader.py`, `backtest/schedule.py` | Implemented | RN-BKT-1.0.0-20261028, RN-BKT-1.1.0-20261029, RN-BKT-1.14.0-20261122 |
| FO-BKT-002 | SRD-BKT-002.001–.019 | DD-BKT-002.001.D01, DD-BKT-002.010.D01 | MD-BKT-002.001.M01, .004.M02, .005.M03, .007.M04, .008.M05, .009.M06, .010.M07, .011.M08 | UT-BKT-002.001–.019 (36 tests, Pass) | `backtest/spec.py`, `backtest/universe.py`, `backtest/cache.py`, `backtest/results.py`, `backtest/service.py`, `backtest/cli.py`, `backtest/steps/stocks.py`, `core/backtest_bridge.py` | Implemented (Phase 0–1) | RN-BKT-1.2.0-20261029, RN-BKT-1.3.1-20261029 |
| FO-BKT-002 | SRD-BKT-002.020–.029 | DD-BKT-002.020.D01 | MD-BKT-002.020.M09, .021.M10, .026.M11 (+ .008.M05, .009.M06, .011.M08) | UT-BKT-002.020–.029 (17 tests, Pass) | `core/expr/__init__.py`, `core/expr/series.py`, `backtest/steps/signals.py`, `backtest/service.py`, `backtest/cli.py`, `core/backtest_bridge.py` | Implemented (Phase 2) | RN-BKT-1.3.0-20261029 |
| FO-BKT-002 | SRD-BKT-002.030–.039 | DD-BKT-002.030.D01 | MD-BKT-002.030.M12 (+ .007.M04, .008.M05, .009.M06) | UT-BKT-002.030–.039 (16 tests, Pass) | `backtest/steps/portfolio.py`, `backtest/results.py`, `backtest/service.py`, `backtest/cli.py` | Implemented (Phase 3) | RN-BKT-1.4.0-20261029 |
| FO-BKT-002 | SRD-BKT-002.050 | DD-BKT-002.020.D01 | MD-BKT-002.021.M10 | UT-BKT-002.050.M10.T01–T02 (2 tests, Pass) | `core/expr/series.py` | Implemented (replaces .023) | RN-BKT-1.5.0-20261029 |
| FO-BKT-002 | SRD-BKT-002.051 | DD-BKT-002.010.D01 | MD-BKT-002.010.M07, .008.M05, .030.M12 | UT-BKT-002.051.M07.T01, UT-BKT-002.051.M12.T01 (2 tests, Pass) | `backtest/steps/stocks.py`, `backtest/steps/portfolio.py`, `backtest/service.py` | Implemented | RN-BKT-1.5.0-20261029 |
| FO-BKT-002 | SRD-BKT-002.080–.081 | None (small step) | MD-BKT-002.080.M14 (+ .008.M05) | UT-BKT-002.080–.081 (5 tests, Pass) | `backtest/steps/recorded.py`, `backtest/service.py`, `backtest/spec.py` | Implemented (Phase 5) | RN-BKT-1.10.0-20261030 |
| FO-BKT-002 | SRD-BKT-002.083–.084 | DD-BKT-002.083.D01, DD-BKT-002.084.D01 | MD-BKT-002.083.M15 (+ .008.M05) | UT-BKT-002.083.M15.T01–T09 (9 tests, Pass) | `backtest/html_report.py`, `backtest/service.py` | Implemented | RN-BKT-1.11.0-20261102, RN-BKT-1.17.0-20261127 |
| FO-BKT-001/002 | SRD-BKT-001.016, SRD-BKT-002.085 | DD-BKT-001.016.D01 | MD-BKT-001.001.M01, .021.M10, .026.M11 | UT-BKT-001.016.M01.T01–T02, UT-BKT-002.085.M10.T01, .M11.T01 (4 tests, Pass) | `backtest/store.py`, `core/expr/series.py`, `backtest/steps/signals.py` | Implemented | RN-BKT-1.11.0-20261102 |
| FO-BKT-001 | SRD-BKT-001.005 (reopened 2026-11-04) | DD-BKT-001.001.D01 | MD-BKT-001.005.M03 | UT-BKT-001.005.M03.T01, T05–T06 (3 tests, Pass) | `backtest/planner.py` | Implemented | RN-BKT-1.13.1-20261104, RN-BKT-1.14.0-20261122 |
| FO-BKT-001 | SRD-BKT-001.017 (ISS-BKT-0002) | DD-BKT-001.001.D01 | MD-BKT-001.017.M02, .017.M04 | UT-BKT-001.006.M04.T03, UT-BKT-001.017.M02.T01, .M04.T01 (3 tests, Pass) | `backtest/downloader.py`, `backtest/settings.py` | Implemented | RN-BKT-1.13.0-20261104 |
| FO-BKT-002 | SRD-BKT-002.086 | None (small step) | MD-BKT-002.001.M01, .008.M05 | UT-BKT-002.086.M01.T01, .M05.T01–T02 (3 tests, Pass) | `backtest/spec.py`, `backtest/service.py` | Implemented | Pending |
| FO-BKT-002 | SRD-BKT-002.037 (ISS-BKT-0001) | DD-BKT-002.084.D01 | MD-BKT-002.030.M12 | UT-BKT-002.037.M12.T02 (1 test, Pass) | `backtest/steps/portfolio.py` | Implemented | RN-BKT-1.11.0-20261102 |
| FO-BKT-002 | SRD-BKT-002.070–.073 | None (stats only) | MD-BKT-002.040.M13 (+ .008.M05) | UT-BKT-002.070–.073.M13 (8 tests, Pass) | `backtest/steps/report.py`, `backtest/service.py` | Implemented (Phase 4b) | RN-BKT-1.9.0-20261030 |
| FO-BKT-002 | SRD-BKT-002.060 | None (small change) | MD-BKT-002.007.M04, MD-BKT-002.008.M05 | UT-BKT-002.060.M04.T01–T02, M05.T01–T02 (Pass) | `backtest/results.py`, `backtest/service.py` | Implemented | RN-BKT-1.8.0-20261030 |
| FO-BKT-001 / FO-BKT-002 | SRD-BKT-001.015, SRD-BKT-002.052 | None (small change) | MD-BKT-001.005.M03, MD-BKT-002.008.M05 | UT-BKT-001.015.M03.T01–T02, UT-BKT-002.052.M05.T01–T02 (Pass) | `backtest/planner.py`, `backtest/service.py`, `backtest/steps/stocks.py`, `gui/app_service.py` | Implemented | RN-BKT-1.7.0-20261030 |
| FO-BKT-001 | SRD-BKT-001.018 | None (small change) | MD-BKT-001.005.M03 | UT-BKT-001.018.M03.T01–T02, UT-BKT-001.015.M03.T02 (Pass) | `backtest/planner.py`, `gui/app_service.py` | Implemented | RN-BKT-1.15.0-20261125 |
| FO-BKT-001 | SRD-BKT-001.019 | None (small change) | MD-BKT-001.005.M03 | UT-BKT-001.019.M03.T01 (Pass) | `backtest/planner.py` | Implemented | RN-BKT-1.17.0-20261127 |
| FO-BKT-001 | SRD-BKT-001.020 (ISS-BKT-0005) | None (small change) | MD-BKT-001.020.M04, .020.M02 | UT-BKT-001.020.M04.T01–T02, .M02.T01 (3 tests, Pass) | `backtest/downloader.py`, `backtest/settings.py` | Implemented | RN-BKT-1.20.0-20261128 |
| FO-BKT-001 | SRD-BKT-001.021, SRD-BKT-002.100 (ISS-BKT-0006) | None (small change) | MD-BKT-001.021.M03, .021.M04, MD-BKT-002.100.M07 | UT-BKT-001.021.M03.T01, .M04.T01, UT-BKT-002.100.M07.T01–T02, UT-GUI-030.014.M02.T03 (5 tests, Pass) | `backtest/downloader.py`, `backtest/planner.py`, `backtest/steps/stocks.py`, `gui/app_service.py` | Implemented | RN-BKT-1.21.0-20261130 |
| FO-BKT-002 | SRD-BKT-002.053 | None (small change) | MD-BKT-002.030.M12, MD-BKT-002.007.M04, MD-BKT-002.083.M15 | UT-BKT-002.053.M12.T01, .M04.T01, .M15.T01 (Pass) | `backtest/steps/portfolio.py`, `backtest/results.py`, `backtest/html_report.py` | Implemented | RN-BKT-1.16.0-20261125 |
| FO-BKT-002 | SRD-BKT-002.040–.047 | None yet (Phase 4a stats only) | MD-BKT-002.040.M13 (+ .007.M04, .008.M05) | UT-BKT-002.040–.047.M13 (14 tests, Pass) | `backtest/steps/report.py`, `backtest/results.py`, `backtest/service.py` | Implemented (Phase 4a) | RN-BKT-1.6.0-20261029 |
| FO-BKT-002 | SRD-BKT-002.082 | DD-EXE-011.026.D01 | MD-BKT-002.021.M10 | UT-BKT-002.082.M10.T01–T02 (2 tests, Pass) | `core/expr/series.py`, `core/expr/__init__.py` | Implemented | RN-EXE-1.39.0-20261031 |
| FO-BKT-002 | SRD-BKT-002.087 | DD-EXE-011.027.D01 | MD-BKT-002.021.M10 | UT-BKT-002.087.M10.T01–T02 (2 tests, Pass) | `core/expr/series.py`, `core/expr/__init__.py` | Implemented | RN-EXE-1.41.0-20261102 |
| FO-BKT-002 | SRD-BKT-002.088 | None (small step) | MD-BKT-002.008.M05 | UT-BKT-002.088.M05.T01–T02 (2 tests, Pass) | `backtest/service.py` | Implemented | RN-BKT-1.12.0-20261103, RN-BKT-1.14.1-20261123 |
| FO-BKT-002 | SRD-BKT-002.089–.090 | DD-BKT-002.083.D01 | MD-BKT-002.083.M15 (+ .008.M05) | UT-BKT-002.089.M15.T01–T02, UT-BKT-002.090.M15.T01 (Pass); UT-BKT-002.053.M15.T01 Replaced | `backtest/html_report.py` | Implemented | RN-BKT-1.17.0-20261127 |
| FO-BKT-002 | SRD-BKT-002.091 | DD-BKT-002.010.D01 | MD-BKT-002.010.M07 | UT-BKT-002.091.M07.T01 (Pass); UT-BKT-002.010.M07.T01 Replaced | `backtest/steps/stocks.py` | Implemented | RN-BKT-1.17.0-20261127 |
| FO-BKT-002 | SRD-BKT-002.092 | DD-BKT-002.092.D01 | MD-BKT-002.030.M12 (+ .008.M05) | UT-BKT-002.092.M12.T01–T02, UT-BKT-002.092.M05.T01 (Pass) | `backtest/steps/portfolio.py`, `backtest/service.py` | Implemented | RN-BKT-1.18.0-20261127 |
| FO-BKT-002 | SRD-BKT-002.093–.095 | DD-BKT-002.093.D01 | MD-BKT-002.093.M16, .030.M12, .001.M01, .008.M05 | UT-BKT-002.093.M12.T01–T03, .093.M16.T01–T03, .094.M01.T01, .095.M16.T01, .095.M05.T01 (9, Pass) | `backtest/steps/sectors.py`, `steps/portfolio.py`, `spec.py`, `service.py` | Implemented | RN-BKT-1.18.0-20261127 |
| FO-BKT-002 | SRD-BKT-002.101–.102 | None (small change; design in module header) | MD-BKT-002.093.M16, .001.M01 | UT-BKT-002.101.M16.T01–T03, .102.M01.T01 (4, Pass) | `backtest/steps/sectors.py`, `spec.py`, `core/market_breadth.py` | Implemented | RN-BKT-1.22.0-20261201 |
| FO-BKT-002 | SRD-BKT-002.103 | None (small change; design in module header) | MD-BKT-002.093.M16, .001.M01 | UT-BKT-002.103.M16.T01–T02, .103.M01.T01 (3, Pass) | `backtest/steps/sectors.py`, `spec.py` | Implemented | RN-BKT-1.23.0-20261202 |
| FO-BKT-002 | SRD-BKT-002.104 | None (module header) | MD-BKT-002.010.M07, .008.M05, .001.M01, .030.M12 | UT-BKT-002.104.M07.T01–T02, .104.M05.T01, .104.M01.T01 (4, Pass) | `backtest/steps/stocks.py`, `service.py`, `spec.py`, `steps/portfolio.py`; `steps/sectors.py` deleted | Implemented | RN-BKT-1.24.0-20261202 |
| FO-BKT-002 | SRD-BKT-002.096–.097 | DD-BKT-002.096.D01 | MD-BKT-002.040.M13, .008.M05 | UT-BKT-002.096.M13.T01, .097.M13.T01–T02 (3, Pass) | `backtest/steps/report.py`, `service.py` | Implemented | RN-BKT-1.18.0-20261127 |
| FO-BKT-002 | SRD-BKT-002.098–.099 | DD-BKT-002.098.D01 | MD-BKT-002.030.M12 | UT-BKT-002.098.M12.T01–T05, .099.M12.T01 (6, Pass) | `backtest/steps/portfolio.py` | Implemented | RN-BKT-1.19.0-20261128 |

## Reverse Traceability: Code → MD → SRD → FO

| Code File | MD ID | SRD IDs | FO ID |
|---|---|---|---|
| `backtest/store.py` | MD-BKT-001.001.M01 | SRD-BKT-001.001–.003, .010–.014 | FO-BKT-001 |
| `backtest/settings.py` | MD-BKT-001.004.M02 | SRD-BKT-001.004 | FO-BKT-001 |
| `backtest/planner.py` | MD-BKT-001.005.M03 | SRD-BKT-001.005, .008 | FO-BKT-001 |
| `backtest/downloader.py` | MD-BKT-001.006.M04 | SRD-BKT-001.006, .007 | FO-BKT-001 |
| `backtest/schedule.py` | MD-BKT-001.009.M05 | SRD-BKT-001.009 | FO-BKT-001 |
| `backtest/spec.py` | MD-BKT-002.001.M01 | SRD-BKT-002.001–.003 | FO-BKT-002 |
| `backtest/universe.py` | MD-BKT-002.004.M02 | SRD-BKT-002.004 | FO-BKT-002 |
| `backtest/cache.py` | MD-BKT-002.005.M03 | SRD-BKT-002.005, .006 | FO-BKT-002 |
| `backtest/results.py` | MD-BKT-002.007.M04 | SRD-BKT-002.007, .039, .040 | FO-BKT-002 |
| `backtest/service.py` | MD-BKT-002.008.M05 | SRD-BKT-002.008, .017, .040 | FO-BKT-002 |
| `backtest/cli.py` | MD-BKT-002.009.M06 | SRD-BKT-002.009 | FO-BKT-002 |
| `backtest/steps/stocks.py` | MD-BKT-002.010.M07 | SRD-BKT-002.010–.016, .018, .019 | FO-BKT-002 |
| `core/backtest_bridge.py` | MD-BKT-002.011.M08 | SRD-BKT-002.011, .029 | FO-BKT-002 |
| `core/expr/__init__.py` | MD-BKT-002.020.M09 | SRD-BKT-002.020 | FO-BKT-002 |
| `core/expr/series.py` | MD-BKT-002.021.M10 | SRD-BKT-002.021–.025, .027 | FO-BKT-002 |
| `backtest/steps/signals.py` | MD-BKT-002.026.M11 | SRD-BKT-002.026, .028 | FO-BKT-002 |
| `backtest/steps/portfolio.py` | MD-BKT-002.030.M12 | SRD-BKT-002.030–.038, .092, .093 | FO-BKT-002 |
| `backtest/steps/sectors.py` | MD-BKT-002.093.M16 | SRD-BKT-002.093, .095, .101 | FO-BKT-002 |
| `backtest/steps/report.py` | MD-BKT-002.040.M13 | SRD-BKT-002.040–.047, .096–.097 | FO-BKT-002 |
| `backtest/html_report.py` | MD-BKT-002.083.M15 | SRD-BKT-002.083–.084 | FO-BKT-002 |
