# ISS-BKT-0005 — Late-listed stocks stay Partial and ask IBKR for days before they existed

**Date:** 2026-11-28
**Tool:** BKT (seen in the GUI Universe table and the log)
**Status:** Fixed (code), app check pending (TODO T275)

## Symptom

PLTR (first trade 2020-09-30) shows a warning icon and amber BT From in the Universe table, though its data is complete. "Select partial" + "Fill selected" then asks IBKR for Jan–Sep 2020, and the log fills with `Error 162 … HMDS query returned no data`.

## Root cause

The Universe status compared every stock with the Backtest Data start (2020-01-01). Saved floors were left out on purpose (ISS-BKT-0003: fake floors once hid 224 old stocks), and Fill selected clears the ticked stocks' floors. So nothing trustworthy told the app when a stock began trading.

## Fix (SRD-BKT-001.020, SRD-GUI-030.014)

- A full download asks IBKR once per stock for its first trade date (head timestamp) and saves it under `first_trade` in `state.json`.
- Requests that end before that date are not sent; the plan starts there too, even after Fill selected.
- The Universe table counts a stock complete when its 3m data starts at that date. A floor alone still does not count.

## Not part of this fix

TXT and TYL have no 3m data from 2024-11-04 to 2026-10-06 (no 2025 file). IBKR answered "no data" for those days on Saturday 2026-11-28; retry on a weekday.

## User action

Select partial → Fill selected once with TWS on. Late-listed stocks then turn complete.
