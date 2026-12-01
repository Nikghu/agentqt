# Revision Note — RN-MCP-1.2.0-20261201

**Version:** 1.2.0
**Date:** 2026-12-01
**Tool:** MCP
**Artifact:** FO-MCP-008 / SRD-MCP-008.001–.006
**Type:** Feature

---

## Summary

The MCP server (`python -m us_swing.mcp`) can now list screener rules, read a preset, create a new rules preset and change an existing one. New presets save at once. A change first shows a Yes/No popup in the MCP client (for example Claude Code) listing what changes; it is saved only on Yes. There is no delete tool.

## Modified Files

| MD ID | File | Change |
|---|---|---|
| MD-MCP-008.001.M01 | `us_swing/src/us_swing/mcp/preset_tools.py` | New: `scr_rules`, `scr_preset_get`, `scr_preset_create`, `scr_preset_update` |
| MD-MCP-007.001.M01 | `us_swing/src/us_swing/mcp/backtest_tools.py`, `mcp/__main__.py` | `build_server()` also registers the preset tools |

## Requirements Addressed

| SRD ID | Description | Status |
|---|---|---|
| SRD-MCP-008.001 | Server registers the preset tools | Implemented |
| SRD-MCP-008.002 | Rule list | Implemented |
| SRD-MCP-008.003 | Read a preset | Implemented |
| SRD-MCP-008.004 | Create without a question | Implemented |
| SRD-MCP-008.005 | Change only after Yes | Implemented |
| SRD-MCP-008.006 | Plain errors; no delete | Implemented |

## Tests

UT-MCP-008.* (8) added, Pass, including a real stdio session with a Yes popup and a client without popups. UT-MCP-007.001.M01.T02 updated for 12 tools. MCP suite 16 pass. ruff clean; mypy --strict clean for the MCP files.
