# ISS-GUI-0026 — Indicator list: long name runs under the "in use" tag

**Date:** 2026-12-01
**Tool:** GUI (Indicator Filters dialog)
**Status:** Fixed

## Symptom

In Indicator Filters, "Breakdown (N-bar low)" was drawn over the "in use" tag in the left list.

## Root cause

The list painted the full name across the whole row, then drew the tag on top at the right.

## Fix

For in-use rows the name now stops before the tag and ends in "…"; the row background still spans the full width (RN-GUI-2.14.3-20261201).
