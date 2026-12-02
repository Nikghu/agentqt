# Revision Note — RN-SCR-2.15.0-20261202

**Version:** 2.15.0
**Date:** 2026-12-02
**Tool:** SCR
**Artifact:** FO-SCR-013 / SRD-SCR-015.020–.022
**Type:** Feature

---

## Summary

Three new screener rules in Relative strength compare the stock's sector with RSP: **Sector rank** (1 = strongest of 11 sectors by sector ETF gain minus RSP gain over N bars), **Sector vs RSP %** (that gain gap) and **Sector map box** (the sector's Rotation Map box is one of the ticked boxes). They work in the live screener and in backtest replay, so the user can make one preset for longs (e.g. rank ≤ 3, vs RSP ≥ 0) and one for shorts (rank ≥ 9, vs RSP ≤ 0). The old Bast backtest equals Momentun_Price + Sector rank ≤ 3 + Sector vs RSP ≥ 0, both 63 bars. Yes / no settings now show as tick boxes.

## Modified Files

| MD ID | File | Change |
|---|---|---|
| MD-SCR-015.020.M43 | `us_swing/src/us_swing/core/indicator_rules/_sector.py` | New: gain gap, ranks, map boxes |
| MD-SCR-015.001.M23 | `us_swing/src/us_swing/core/indicator_rules/_catalogue.py` | 3 sector specs, `bool` param kind, `sector` context |
| MD-SCR-015.009.M26 | `us_swing/src/us_swing/core/indicator_rules/_evaluate.py` | `RuleContext.sectors/sector_closes/tables`; sector branch |
| MD-SCR-015.006.M24 | `us_swing/src/us_swing/core/indicator_rules/_rules.py` | Bool params shown by name |
| MD-SCR-002.001.M04 | `us_swing/src/us_swing/screener/screeners/indicator.py` | Sector inputs, `SectorDataUnavailableError` |
| MD-SCR-003.001.M10 | `us_swing/src/us_swing/screener/executor.py` | `sectors` passed to screeners |
| MD-GUI-015.011.M05 | `us_swing/src/us_swing/gui/indicator_params_dialog.py` | Tick boxes for bool params |
| — | `us_swing/src/us_swing/gui/screener_panel.py`, `core/backtest_bridge.py` | Fetch RSP + ETFs; pass sectors |

## Requirements Addressed

| SRD ID | Description | Status |
|---|---|---|
| SRD-SCR-015.020 | Sector rank, Sector vs RSP %, Sector map box | Implemented |
| SRD-SCR-015.021 | Sector inputs and missing-data message | Implemented |
| SRD-SCR-015.022 | Tick boxes for yes / no settings | Implemented |

## Tests

UT-SCR-015.020.M43.T01, .020.M26.T01–T04, .021.M04.T01–T02, .022.M05.T01 added, Pass. ruff clean; mypy --strict shows no new errors in changed files (2 older executor errors remain). Scheduled screener runs (no bars passed) do not fetch RSP / ETF bars yet — TODO T286.
