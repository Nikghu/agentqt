# ISS-BKT-0006 — RS-rule backtest stops at Step 1: SPY daily candles missing before Sep 2019

**Date:** 2026-11-30
**Tool:** BKT (seen in the Backtest screen and the log)
**Status:** Fixed (code); data repaired by hand on 2026-11-30; app check pending (TODO T279)

## Symptom

A backtest from 02-01-2019 with a screener using the RS rule stops in Step 1 with
`02-01-2019: Benchmark data for 'SPY' is not available in price_1d. Run bootstrap_benchmark() first.`
The same run from 01-11-2019 works. It looked like an exe-only problem, but it is not.

## Root cause

- SPY daily candles in Backtest Data started on 2019-09-23 (first downloaded when the start was 2020-01-01).
- `state.json` held a wrong floor for SPY (2024-01-02), so the planner never asked for older SPY days after the start moved to 2019-01-01. ODFL had the same kind of wrong floor (2024-05-07).
- The Step 1 check only asked "is any SPY saved?", not "does SPY cover the start date?", so the run started and failed on the first day.
- The error text was developer text.

## Fix (SRD-BKT-001.021, SRD-BKT-002.100)

- SPY, RSP and the sector ETFs ignore saved floors in the plan.
- No floor is saved, and an old floor is ignored, for a stock whose IBKR first trade date is on or before the start.
- An RS-rule run is refused up front with SPY's first date when SPY starts on or after the start date.
- The screener's missing-SPY error is plain text.

## Data repair (done 2026-11-30)

SPY floor removed (backup `state.json.before_spy_fix`) and SPY 1d filled from TWS: now 2018-09-24 to 2026-11-27, same 2,056 days as RSP.

## User action

ODFL: Download (or Fill selected) once with TWS on; its older days are now asked again.
