# ISS-GUI-0025 — Backtest report crashes when a run has 0 trades

**Date:** 2026-11-30
**Tool:** GUI (Backtest report)
**Status:** Fixed

## Symptom

Run "Bast_short" (0 trades) logged a CRITICAL uncaught error after Step 4: `ValueError: cannot convert float NaN to integer` in the report's Win rate note.

## Root cause

`kpi_notes()` rounded win rate × trades (NaN with 0 trades) before its own blank-note check.

## Fix

Check the win count first; the Win rate note is blank when it is unknown (RN-GUI-2.14.2-20261130).
