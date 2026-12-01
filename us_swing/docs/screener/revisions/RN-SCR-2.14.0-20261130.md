# Revision Note — RN-SCR-2.14.0-20261130

**Version:** 2.14.0
**Date:** 2026-11-30
**Tool:** SCR (indicator rule library; used by live screener and backtest Step 1)
**Artifact:** FO-SCR-013 / SRD-SCR-015.018–.019
**Type:** Feature

---

## Summary

Short screeners can now mirror long ones. New rule **Breakdown (N-bar low)** (close below the lowest close of the previous N bars) and a new **at most** condition on RS Index; with a slope set, at most needs a falling RS line. Both are picked by the user in the preset rule editor; existing presets are unchanged.

## Modified Files

| MD ID | File | Change |
|---|---|---|
| MD-SCR-015.008.M25 | `us_swing/src/us_swing/core/indicator_rules/_ta.py` | `n_bar_breakdown()` |
| MD-SCR-015.001.M23 | `us_swing/src/us_swing/core/indicator_rules/_catalogue.py` | Breakdown entry; RS Index allows at most |
| MD-SCR-015.009.M26 | `us_swing/src/us_swing/core/indicator_rules/_evaluate.py` | `rs_slope_down()`; slope direction follows the condition |

## Requirements Addressed

| SRD ID | Description | Status |
|---|---|---|
| SRD-SCR-015.018 | Breakdown (N-bar low) rule | Implemented |
| SRD-SCR-015.019 | RS Index at most with falling slope | Implemented |

## Tests

UT-SCR-015.018.M26.T01, UT-SCR-015.019.M26.T01–T02 added, Pass; UT-SCR-015.013.M23.T01 updated (22 indicators). Rule, screener and GUI rule suites: 463 pass; 2 older failures in `test_preset.py` and a missing-module import in `test_llm_claude_screener.py` were there before. ruff and mypy --strict clean.

## User data

Preset "Breakdown_Price" (user presets) updated to the exact mirror of Momentun_Price: Breakdown 10, RS at most 75 with falling 63-day slope; median 12 stocks a day on 25 sample days (Momentun_Price: 10).
