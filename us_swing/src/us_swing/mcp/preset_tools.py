"""
Module: MD-MCP-008.001.M01 — Screener preset MCP tools
Parent SRD: SRD-MCP-008.001 – SRD-MCP-008.006

List the rule catalogue, read a screener preset, create one, and change one
after the user says yes in the MCP client. There is no delete tool.
"""
from __future__ import annotations

import logging
import uuid
from collections.abc import Callable
from typing import Any

from mcp.server.fastmcp import Context, FastMCP
from pydantic import BaseModel

from us_swing.core.indicator_rules import (
    CATALOGUE,
    IndicatorRuleError,
    Rule,
    rule_summary,
    rules_from_config,
    rules_to_config,
)
from us_swing.screener.manager import PresetManager
from us_swing.screener.preset import (
    GroupLogic,
    Preset,
    PresetType,
    ScreenerGroup,
    ScreenerRef,
)

_log = logging.getLogger(__name__)

RULES_SCREENER = "indicator_composite"
TOOL_NAMES = ("scr_rules", "scr_preset_get", "scr_preset_create", "scr_preset_update")
TIMEFRAMES = ("1d", "1w")

Result = dict[str, Any]


class Confirm(BaseModel):
    """The yes/no answer the MCP client asks the user for."""

    confirm: bool


def _rules(raw: list[dict[str, Any]]) -> list[Rule]:
    """Check rules against the catalogue; raise ValueError with a plain message."""
    if not raw:
        raise ValueError("Give at least one rule")
    try:
        rules = rules_from_config({"rules": raw})
    except IndicatorRuleError as exc:
        raise ValueError(str(exc)) from exc
    for rule in rules:
        if rule.condition.needs_value and rule.value is None:
            raise ValueError(f"{rule_summary(rule)} needs a value")
        if rule.condition.needs_to and rule.to is None:
            raise ValueError(f"{rule_summary(rule)} needs a 'to' value")
    return rules


def _rules_ref(preset: Preset) -> ScreenerRef | None:
    refs = [r for g in preset.groups for r in g.screeners] + list(preset.screeners)
    rule_refs = [r for r in refs if r.screener_id == RULES_SCREENER]
    return rule_refs[0] if len(refs) == 1 and rule_refs else None


def _view(preset: Preset) -> Result:
    ref = _rules_ref(preset)
    rules = rules_from_config(ref.config) if ref else []
    return {
        "id": preset.id, "name": preset.name, "description": preset.description,
        "timeframe": preset.timeframe, "trading_styles": list(preset.trading_styles),
        "editable_rules": ref is not None,
        "rules": rules_to_config(rules)["rules"],
        "summary": [rule_summary(r) for r in rules if r.enabled],
    }


class PresetTools:
    """Tool bodies, kept apart from the server so tests can call them directly."""

    def __init__(self, manager: PresetManager,
                 default_user: Callable[[], str] = lambda: "1") -> None:
        self._mgr = manager
        self._default_user = default_user

    def _user(self, user_id: str) -> str:
        return user_id or self._default_user()

    def _guard(self, name: str, exc: Exception) -> Result:
        _log.warning("[Screener MCP] %s failed: %s", name, exc)
        return {"error": str(exc) or type(exc).__name__}

    def scr_rules(self) -> Result:
        """Every rule a screener can use: id, conditions, value range and settings."""
        return {"rules": [
            {"id": s.id, "name": s.name, "category": s.category.value,
             "description": s.description,
             "conditions": [c.value for c in s.conditions],
             "value_range": [s.value_min, s.value_max], "unit": s.unit,
             "settings": [{"key": p.key, "label": p.label, "default": p.default,
                           "min": p.min, "max": p.max} for p in s.params]}
            for s in CATALOGUE if s.available
        ]}

    def scr_preset_get(self, preset_id: str, user_id: str = "") -> Result:
        """One screener preset with its rules; ``editable_rules`` is false for mixed presets."""
        try:
            return _view(self._mgr.load_preset(preset_id, self._user(user_id)))
        except Exception as exc:  # noqa: BLE001 — sent back to the agent as a message
            return self._guard("scr_preset_get", exc)

    def scr_preset_create(self, name: str, rules: list[dict[str, Any]], description: str = "",
                          timeframe: str = "1d", trading_styles: list[str] | None = None,
                          user_id: str = "") -> Result:
        """Save a new rules screener. Each rule: indicator_id, condition, value, to, params.

        Saved at once, without a question to the user. Names must be new.
        """
        try:
            user = self._user(user_id)
            name = name.strip()
            if not name:
                raise ValueError("Give the screener a name")
            if any(p.name.lower() == name.lower() for p in self._mgr.list_user_presets(user)):
                raise ValueError(f"A screener named {name} already exists; use scr_preset_update")
            ref = ScreenerRef(RULES_SCREENER, config=rules_to_config(_rules(rules)))
            preset = Preset(
                id=uuid.uuid4().hex[:8], name=name, description=description.strip(),
                preset_type=PresetType.COMPOSITE,
                groups=[ScreenerGroup("g1", GroupLogic.AND, [ref])],
                timeframe=timeframe, trading_styles=list(trading_styles or ["swing"]),
            )
            preset.validate()
            self._mgr.create_preset(preset, user_id=user)
            _log.info("[Screener MCP] Saved new screener %s", name)
            return {"saved": True, **_view(preset)}
        except Exception as exc:  # noqa: BLE001
            return self._guard("scr_preset_create", exc)

    async def scr_preset_update(self, preset_id: str, ctx: Context,  # type: ignore[type-arg]
                                rules: list[dict[str, Any]] | None = None,
                                name: str | None = None, description: str | None = None,
                                timeframe: str | None = None, user_id: str = "") -> Result:
        """Change a screener you own. The user is asked Yes/No first; nothing is saved on No.

        Omitted fields keep their value; ``rules`` replaces the whole rule list.
        """
        try:
            user = self._user(user_id)
            preset = self._mgr.load_preset(preset_id, user)
            updates, changes = self._changes(preset, rules, name, description, timeframe)
            if not updates:
                raise ValueError("Nothing to change")
            question = f"Change screener {preset.name}?\n" + "\n".join(changes)
            answer = await ctx.elicit(question, Confirm)
            if answer.action != "accept" or not answer.data.confirm:
                _log.info("[Screener MCP] Change to %s not saved: user said no", preset.name)
                return {"saved": False, "message": "You said no, so nothing was changed"}
            saved = self._mgr.update_preset(preset_id, updates, user)
            _log.info("[Screener MCP] Saved changes to screener %s", saved.name)
            return {"saved": True, **_view(saved)}
        except Exception as exc:  # noqa: BLE001
            return self._guard("scr_preset_update", exc)

    def _changes(self, preset: Preset, rules: list[dict[str, Any]] | None, name: str | None,
                 description: str | None, timeframe: str | None
                 ) -> tuple[dict[str, Any], list[str]]:
        updates: dict[str, Any] = {}
        changes: list[str] = []
        if name is not None and name.strip() and name.strip() != preset.name:
            updates["name"] = name.strip()
            changes.append(f"Name: {preset.name} → {name.strip()}")
        if description is not None and description.strip() != preset.description:
            updates["description"] = description.strip()
            changes.append("Description: new text")
        if timeframe is not None and timeframe != preset.timeframe:
            if timeframe not in TIMEFRAMES:
                raise ValueError("Timeframe must be 1d or 1w")
            updates["timeframe"] = timeframe
            changes.append(f"Timeframe: {preset.timeframe} → {timeframe}")
        if rules is not None:
            ref = _rules_ref(preset)
            if ref is None:
                raise ValueError("This screener mixes several screeners; change its rules "
                                 "in the app")
            old_rules, new_rules = rules_from_config(ref.config), _rules(rules)
            if old_rules != new_rules:
                old = [rule_summary(r) for r in old_rules if r.enabled]
                new = [rule_summary(r) for r in new_rules if r.enabled]
                group = ScreenerGroup("g1", GroupLogic.AND, [ScreenerRef(
                    RULES_SCREENER, config=rules_to_config(new_rules))])
                updates.update({"groups": [group], "screeners": []})
                changes.append(f"Rules: {', '.join(old) or 'none'} → {', '.join(new)}")
        return updates, changes


def register(server: FastMCP, tools: PresetTools) -> None:
    """Add the screener preset tools to ``server`` (SRD-MCP-008.001)."""
    for name in TOOL_NAMES:
        server.add_tool(getattr(tools, name), name=name)


def default_preset_tools() -> PresetTools:
    """Tools on the app's real preset folder and first user."""
    from us_swing.core.backtest_bridge import default_user_id  # noqa: PLC0415

    return PresetTools(PresetManager(), default_user_id)
