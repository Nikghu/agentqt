# Revision Note — RN-BKT-1.20.0-20261128

**Version:** 1.20.0
**Date:** 2026-11-28
**Tool:** BKT (+ GUI Universe table)
**Artifact:** FO-BKT-001 / SRD-BKT-001.020, FO-GUI-030 / SRD-GUI-030.014
**Type:** Bugfix (ISS-BKT-0005)

---

## Summary

Stocks that listed after the Backtest Data start (e.g. PLTR, 2020-09-30) stayed Partial and Fill selected kept asking IBKR for days before they traded (Error 162). A full download now asks IBKR once per stock for its first trade date, saves it, never requests before it, and the Universe table counts the stock complete from that date.

---

## Modified Files

| MD ID | File | Change |
|---|---|---|
| MD-BKT-001.020.M04 | `us_swing/src/us_swing/backtest/downloader.py` | `_first_trade()` asks the head timestamp once per stock (not in delta); `_below_floor()` skips jobs ending before it |
| MD-BKT-001.020.M02 | `us_swing/src/us_swing/backtest/settings.py` | `DownloadState.first_trade` saved under `first_trade` |
| MD-GUI-030.014.M02 | `us_swing/src/us_swing/gui/app_service.py` | Plan starts at the first trade date; Universe status uses it |

---

## Requirements Addressed

| SRD ID | Description | Status |
|---|---|---|
| SRD-BKT-001.020 | Ask and save IBKR's first trade date; no request ends before it | Implemented |
| SRD-GUI-030.014 | Universe counts a late-listed stock complete from its first trade date | Implemented |

---

## Tests

UT-BKT-001.020.M04.T01–T02, UT-BKT-001.020.M02.T01, UT-GUI-030.014.M02.T01–T02 added, Pass. Backtest + Universe suites: 247 pass. ruff clean; mypy --strict clean for changed files. Code review: approve.

## User action

With TWS on: Select partial → Fill selected once (TODO T275).
