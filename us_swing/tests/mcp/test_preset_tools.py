"""Tests for SRD-MCP-008.001–.006 — MD-MCP-008.001.M01 (screener preset MCP tools)."""
from __future__ import annotations

import asyncio
import json
import os
import sys
from dataclasses import dataclass
from pathlib import Path
from typing import Any

from mcp import ClientSession, StdioServerParameters
from mcp.client.stdio import stdio_client
from mcp.types import ElicitResult

from us_swing.mcp.backtest_tools import BacktestTools, build_server
from us_swing.mcp.preset_tools import TOOL_NAMES, Confirm, PresetTools
from us_swing.screener.manager import PresetManager
from us_swing.screener.preset import Preset, PresetType, ScreenerGroup, ScreenerRef

_SRC = Path(__file__).resolve().parents[2] / "src"
_RULES: list[dict[str, Any]] = [
    {"indicator_id": "breakdown", "condition": "is_true", "params": {"lookback": 10}},
    {"indicator_id": "rs_index", "condition": "at_most", "value": 75,
     "params": {"slope_days": 63}},
]


@dataclass
class _Answer:
    action: str
    data: Confirm


class _Ctx:
    """Stands in for the MCP client's Yes/No popup."""

    def __init__(self, action: str = "accept", confirm: bool = True) -> None:
        self.answer = _Answer(action, Confirm(confirm=confirm))
        self.questions: list[str] = []

    async def elicit(self, message: str, schema: type[Confirm]) -> _Answer:
        self.questions.append(message)
        return self.answer


def _tools(tmp_path: Path) -> PresetTools:
    return PresetTools(PresetManager(tmp_path), lambda: "7")


def _update(tools: PresetTools, ctx: _Ctx, preset_id: str, **kw: Any) -> dict[str, Any]:
    return asyncio.run(tools.scr_preset_update(preset_id, ctx, **kw))  # type: ignore[arg-type]


def test_server_lists_preset_tools() -> None:
    """UT-MCP-008.001.M01.T01: The server adds the 4 tools; the popup context is hidden."""
    server = build_server(BacktestTools.__new__(BacktestTools),
                          PresetTools.__new__(PresetTools))
    listed = {t.name: t for t in asyncio.run(server.list_tools())}

    assert set(TOOL_NAMES) <= set(listed)
    assert "ctx" not in listed["scr_preset_update"].inputSchema["properties"]


def test_rules_catalogue(tmp_path: Path) -> None:
    """UT-MCP-008.002.M01.T01: Rules list shows ids, conditions and settings."""
    rules = {r["id"]: r for r in _tools(tmp_path).scr_rules()["rules"]}

    assert rules["breakdown"]["settings"][0]["key"] == "lookback"
    assert rules["rs_index"]["conditions"] == ["at_least", "at_most"]


def test_create_and_get(tmp_path: Path) -> None:
    """UT-MCP-008.004.M01.T01: A new screener saves at once and reads back."""
    tools = _tools(tmp_path)

    made = tools.scr_preset_create("Short 10", _RULES, description="test")
    got = tools.scr_preset_get(made["id"])

    assert made["saved"] is True
    assert (tmp_path / "presets_user" / "7" / f"{made['id']}.json").exists()
    assert got["name"] == "Short 10" and got["editable_rules"] is True
    assert got["summary"] == ["Breakdown 10", "RS ≤ 75 sl63"]
    assert got["rules"][0]["params"] == {"lookback": 10.0}


def test_create_refusals(tmp_path: Path) -> None:
    """UT-MCP-008.004.M01.T02: Bad input gives a plain error and saves nothing."""
    tools = _tools(tmp_path)
    tools.scr_preset_create("Short 10", _RULES)

    assert "already exists" in tools.scr_preset_create("short 10", _RULES)["error"]
    assert "Unknown" in tools.scr_preset_create(
        "A", [{"indicator_id": "nope", "condition": "is_true"}])["error"]
    assert "needs a value" in tools.scr_preset_create(
        "B", [{"indicator_id": "rsi", "condition": "at_least"}])["error"]
    assert "at least one rule" in tools.scr_preset_create("C", [])["error"]
    assert "error" in tools.scr_preset_get("missing")
    assert len(list((tmp_path / "presets_user" / "7").glob("*.json"))) == 1


def test_update_after_yes(tmp_path: Path) -> None:
    """UT-MCP-008.005.M01.T01: Yes saves the change; the question lists it."""
    tools = _tools(tmp_path)
    pid = tools.scr_preset_create("Short 10", _RULES)["id"]
    ctx = _Ctx()
    new_rules = [dict(_RULES[1], value=70)]

    out = _update(tools, ctx, pid, rules=new_rules, timeframe="1w")

    assert out["saved"] is True and out["timeframe"] == "1w"
    assert tools.scr_preset_get(pid)["summary"] == ["RS ≤ 70 sl63"]
    assert "Breakdown 10, RS ≤ 75 sl63 → RS ≤ 70 sl63" in ctx.questions[0]
    assert "Timeframe: 1d → 1w" in ctx.questions[0]


def test_update_after_no(tmp_path: Path) -> None:
    """UT-MCP-008.005.M01.T02: No, decline or cancel saves nothing."""
    tools = _tools(tmp_path)
    pid = tools.scr_preset_create("Short 10", _RULES)["id"]

    for ctx in (_Ctx(confirm=False), _Ctx("decline"), _Ctx("cancel")):
        assert _update(tools, ctx, pid, name="Renamed")["saved"] is False
    assert tools.scr_preset_get(pid)["name"] == "Short 10"


def test_update_refusals(tmp_path: Path) -> None:
    """UT-MCP-008.006.M01.T01: No question is asked for a change that cannot be saved."""
    tools = _tools(tmp_path)
    mgr = PresetManager(tmp_path)
    mixed = Preset(id="mix1", name="Mixed", preset_type=PresetType.COMPOSITE, groups=[
        ScreenerGroup("g1", screeners=[ScreenerRef("rsi"), ScreenerRef("volume")])])
    mgr.create_preset(mixed, user_id="7")
    pid = tools.scr_preset_create("Short 10", _RULES)["id"]
    ctx = _Ctx()

    assert "in the app" in _update(tools, ctx, "mix1", rules=_RULES)["error"]
    assert "Nothing to change" in _update(tools, ctx, pid, rules=_RULES)["error"]
    assert "1d or 1w" in _update(tools, ctx, pid, timeframe="4h")["error"]
    assert "not found" in _update(tools, ctx, "missing", name="X")["error"]
    assert ctx.questions == []


def test_stdio_popup(tmp_path: Path) -> None:
    """UT-MCP-008.005.M01.T03: Real stdio session: popup Yes saves; a client without popups is refused."""
    env = {**os.environ, "PYTHONPATH": os.pathsep.join([str(_SRC), str(_SRC.parent / "sdk")]),
           "USERPROFILE": str(tmp_path), "HOME": str(tmp_path)}
    params = StdioServerParameters(command=sys.executable, args=["-m", "us_swing.mcp"],
                                   env=env)
    asked: list[str] = []

    async def say_yes(_ctx: Any, req: Any) -> ElicitResult:
        asked.append(req.message)
        return ElicitResult(action="accept", content={"confirm": True})

    async def call(client: ClientSession, tool: str, args: dict[str, Any]) -> dict[str, Any]:
        answer = await client.call_tool(tool, args)
        out: dict[str, Any] = json.loads(getattr(answer.content[0], "text", "{}"))
        return out

    async def session() -> tuple[dict[str, Any], dict[str, Any]]:
        async with stdio_client(params) as (read, write):
            async with ClientSession(read, write, elicitation_callback=say_yes) as client:
                await client.initialize()
                made = await call(client, "scr_preset_create", {"name": "S", "rules": _RULES})
                changed = await call(client, "scr_preset_update",
                                     {"preset_id": made["id"], "name": "S2"})
        async with stdio_client(params) as (read, write):
            async with ClientSession(read, write) as client:
                await client.initialize()
                refused = await call(client, "scr_preset_update",
                                     {"preset_id": made["id"], "name": "S3"})
        return changed, refused

    changed, refused = asyncio.run(asyncio.wait_for(session(), 90))

    assert changed["saved"] is True and changed["name"] == "S2"
    assert asked and "Name: S → S2" in asked[0]
    assert "error" in refused
