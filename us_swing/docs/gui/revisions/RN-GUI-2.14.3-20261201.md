# Revision Note — RN-GUI-2.14.3-20261201

**Version:** 2.14.3
**Date:** 2026-12-01
**Tool:** GUI
**Artifact:** ISS-GUI-0026 / SRD-GUI-015.003
**Type:** Bug fix

---

## Summary

In the Indicator Filters list, a long indicator name no longer runs under the "in use" tag; it ends in "…" before the tag.

## Modified Files

| MD ID | File | Change |
|---|---|---|
| MD-GUI-015.003.M04 | `us_swing/src/us_swing/gui/indicator_library_model.py` | `LibraryItemDelegate` keeps the tag's space free; `tag_width()` |

## Tests

UT-GUI-015.003.M04.T04 added, Pass. Library and rules dialog tests: 22 pass. ruff and mypy --strict clean.
