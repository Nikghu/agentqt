# Revision Note — RN-GUI-2.14.0-20261130

**Version:** 2.14.0
**Date:** 2026-11-30
**Tool:** GUI
**Artifact:** FO-GUI-048 / SRD-GUI-048.001–.006
**Type:** Feature

---

## Summary

The Dashboard gets a Market page. Trading and Market chips sit first in the KPI strip. Trading is the Dashboard as before. Market shows:
- a Breadth Heat Calendar: for each sector, the % of its S&P 500 stocks closing above their 20-day average, over the last 40 sessions;
- a Rotation Map: each sector ETF's trend and momentum against RSP, with a 10-session trail, Play and a slider;
- the sector move bars, with 1W, 1M and 3M chips.

The app opens on the page used last. Market views reload after each candle update.

---

## Modified Files

| MD ID | File | Change |
|---|---|---|
| MD-GUI-048.001.M01 | `us_swing/src/us_swing/gui/dashboard_panel.py` | Trading and Market chips; page stack; remembered page; reload after candle updates (SRD-GUI-048.001, .006) |
| MD-GUI-048.002.M02 | `us_swing/src/us_swing/core/market_breadth.py` | New: sector breadth and Rotation Map maths (SRD-GUI-048.002–.003) |
| MD-GUI-048.002.M03 | `us_swing/src/us_swing/gui/market_page.py` | New: Market page, Breadth Heat Calendar, Rotation Map with Play (SRD-GUI-048.002–.006) |

---

## Requirements Addressed

| SRD ID | Description | Status |
|---|---|---|
| SRD-GUI-048.001 | Trading and Market chips switch the area under the KPI strip | Implemented |
| SRD-GUI-048.002 | Breadth Heat Calendar per sector, 40 sessions | Implemented |
| SRD-GUI-048.003 | Rotation Map of sector ETFs against RSP with 10-session trails | Implemented |
| SRD-GUI-048.004 | Play and slider for the Rotation Map | Implemented |
| SRD-GUI-048.005 | Sector move bars on the Market page | Implemented |
| SRD-GUI-048.006 | Market views load on open and after candle updates | Implemented |

---

## Tests

11 new UTs pass: UT-GUI-048.001.M01.T01–T02, .006.M01.T01, .002.M02.T01–T02, .003.M02.T01–T02, .002.M03.T01–T02, .004.M03.T01 and .006.M03.T01. The existing Dashboard and Sector Rotation tests also pass (67 in all).

---

## Notes

- Raw daily ratios made the Rotation Map trails jump about 2.6 times more, so the ETF ÷ RSP ratio is smoothed over 5 sessions first.
- Breadth uses the current S&P 500 list, so a stock that joined lately counts only from its 20th close.
- When several sectors bunch up near the centre of the map, some names overlap.
