"""Tests for MD-GUI-031.055.M09 — gui/backtest_reports.py."""
from __future__ import annotations

import sys
import types
from datetime import date, datetime, timezone
from pathlib import Path
from typing import Any

import pytest

_web_stub = types.ModuleType("PyQt6.QtWebEngineWidgets")
_web_stub.QWebEngineView = object  # type: ignore[attr-defined]
sys.modules.setdefault("PyQt6.QtWebEngineWidgets", _web_stub)

from us_swing.backtest.results import RunRow  # noqa: E402
from us_swing.backtest.service import SavedReport  # noqa: E402
from us_swing.backtest.spec import (  # noqa: E402
    Period,
    RunPlan,
    ScreenerSpec,
    StrategySpec,
    UniverseSpec,
)
from us_swing.gui.backtest_reports import (  # noqa: E402
    ReportsView,
    html_file_name,
    plan_sections,
)


def saved_report(run_id: str = "r1", name: str = "IT run", net: float = -25.0) -> SavedReport:
    plan = RunPlan(name, Period(date(2026, 1, 2), date(2026, 10, 28)),
                   universe=UniverseSpec("sector", ("Information Technology",)),
                   strategies=(StrategySpec("ST_AUTO"),))
    run = RunRow(run_id, name, plan.to_json(), "done",
                 datetime(2026, 10, 30, 8, 0, tzinfo=timezone.utc), None, "", "my note")
    return SavedReport(run, plan, 103, net, net / 2000, -0.304)


class _FakeService:
    def __init__(self) -> None:
        self.saved = [saved_report(), saved_report("r2", "Other", 12.0)]
        self.calls: list[tuple[str, ...]] = []

    def saved_reports(self) -> list[SavedReport]:
        return self.saved

    def rename_run(self, run_id: str, name: str) -> None:
        self.calls.append(("rename", run_id, name))

    def set_note(self, run_id: str, note: str) -> None:
        self.calls.append(("note", run_id, note))

    def delete_run(self, run_id: str) -> None:
        self.calls.append(("delete", run_id))

    def preset_name(self, preset_id: str, _user_id: str) -> str:
        return {"p1": "Momentum Price"}.get(preset_id, preset_id)

    def export_html(self, run_id: str, path: Path, _user_id: str = "") -> Path:
        self.calls.append(("html", run_id, path.name))
        return path


@pytest.fixture()
def view(qtbot: Any) -> ReportsView:
    widget = ReportsView(_FakeService())  # type: ignore[arg-type]
    qtbot.addWidget(widget)
    widget.set_saved(widget._service.saved_reports())  # type: ignore[attr-defined]
    return widget


def test_table_and_details(view: ReportsView) -> None:
    """UT-GUI-031.055.M09.T01: Saved runs fill the table; the first run's details show."""
    assert view.table.rowCount() == 2
    assert view.table.item(0, 8).text() == "Information Technology"  # type: ignore[union-attr]
    assert view.table.item(0, 3).text() == "-1.2%"  # type: ignore[union-attr]
    assert view.table.item(0, 4).text() == "-30.4%"  # type: ignore[union-attr]
    assert view.name.text() == "IT run"
    assert view.note.toPlainText() == "my note"
    assert view.sheet_values()["ST_AUTO"] == "Allocation 100% · per trade 100%"
    assert view.sheet_values()["Stocks"] == "Information Technology"
    assert not view.facts.isVisibleTo(view)
    view.table.selectRow(1)
    assert view.name.text() == "Other"


def test_empty_list(view: ReportsView) -> None:
    """UT-GUI-031.055.M09.T02: No saved run disables the actions and says so."""
    view.set_saved([])

    assert not view.open_btn.isEnabled()
    assert not view.delete_btn.isEnabled()
    assert view.facts.text() == "Run a backtest to save a report"


def test_rename_note_open(view: ReportsView, qtbot: Any) -> None:
    """UT-GUI-031.055.M09.T03: Rename and Save note go to the service; Open sends the run."""
    service = view._service
    opened: list[SavedReport] = []
    view.open_requested.connect(opened.append)

    view.name.setText("New name")
    view.rename_btn.click()
    view.note.setPlainText("better")
    view.note_btn.click()
    view.open_btn.click()

    assert service.calls == [("rename", "r1", "New name"), ("note", "r1", "better")]  # type: ignore[attr-defined]
    assert opened[0].run.run_id == "r1"
    qtbot.waitUntil(lambda: not view._workers)


def test_download_html(view: ReportsView, monkeypatch: pytest.MonkeyPatch,
                       qtbot: Any) -> None:
    """UT-GUI-031.082.M09.T01: Download saves the picked run as HTML; Cancel in the dialog does nothing."""
    service = view._service
    asked: list[Path] = []
    answers = iter([None, Path("C:/tmp/run.html")])
    monkeypatch.setattr(view, "ask_html_path", lambda p: asked.append(p) or next(answers))

    view.html_btn.click()
    assert service.calls == []  # type: ignore[attr-defined]
    view.html_btn.click()
    qtbot.waitUntil(lambda: not view._workers)

    assert asked[0].name == html_file_name(view.saved[0])
    assert asked[0].name.startswith("IT_run_2026-10-30_") and asked[0].suffix == ".html"
    assert service.calls == [("html", "r1", "run.html")]  # type: ignore[attr-defined]
    assert view.html_btn.text() == "Download" and view.html_btn.isEnabled()
    view.set_saved([])
    assert not view.html_btn.isEnabled()


def test_delete_needs_confirm(view: ReportsView, monkeypatch: pytest.MonkeyPatch,
                              qtbot: Any) -> None:
    """UT-GUI-031.055.M09.T04: Delete does nothing when not confirmed, deletes when confirmed."""
    service = view._service
    answers = iter([False, True])
    monkeypatch.setattr(view, "confirm_delete", lambda _rep: next(answers))

    view.delete_btn.click()
    assert service.calls == []  # type: ignore[attr-defined]
    view.delete_btn.click()
    assert service.calls == [("delete", "r1")]  # type: ignore[attr-defined]
    qtbot.waitUntil(lambda: not view._workers)


def test_multi_select_delete(view: ReportsView, monkeypatch: pytest.MonkeyPatch,
                             qtbot: Any) -> None:
    """UT-GUI-031.055.M09.T06: Several picked runs are deleted after one confirm."""
    service = view._service
    asked: list[int] = []
    monkeypatch.setattr(view, "confirm_delete", lambda reps: asked.append(len(reps)) or True)

    view.table.selectAll()
    assert view.facts.text() == "2 runs selected"
    assert view.delete_btn.text() == "Delete (2)"
    assert not view.open_btn.isEnabled() and not view.rename_btn.isEnabled()
    view.delete_btn.click()

    assert asked == [2]
    assert service.calls == [("delete", "r1"), ("delete", "r2")]  # type: ignore[attr-defined]
    qtbot.waitUntil(lambda: not view._workers)


def test_plan_sections_names_mode() -> None:
    """UT-GUI-031.055.M09.T05: Plan facts group the names, strategy, capital and costs."""
    rep = saved_report()
    plan = RunPlan("x", rep.plan.period, universe=UniverseSpec("names", names=("AAPL", "MSFT")))

    sections = dict(plan_sections(SavedReport(rep.run, plan, 0, 0.0, 0.0, 0.0)))

    assert list(sections) == ["UNIVERSE", "STRATEGY", "MONEY"]
    assert ("Stocks", "AAPL, MSFT") in sections["UNIVERSE"]
    assert ("Screener", "—") in sections["UNIVERSE"]
    assert sections["STRATEGY"] == [("None", "")]
    assert ("Costs", "$1 an order · 5 bps") in sections["MONEY"]


def test_many_sectors_show_a_count() -> None:
    """UT-GUI-031.055.M09.T07: More than two sectors show as a count."""
    rep = saved_report()
    plan = RunPlan("x", rep.plan.period,
                   universe=UniverseSpec("sector", ("Energy", "Financials", "Utilities")))

    sections = dict(plan_sections(SavedReport(rep.run, plan, 0, 0.0, 0.0, 0.0)))

    assert ("Stocks", "3 sectors") in sections["UNIVERSE"]


def test_details_show_screener_name(view: ReportsView) -> None:
    """UT-GUI-031.055.M09.T08: The details sheet shows the run's screener name."""
    rep = saved_report()
    plan = RunPlan("x", rep.plan.period, screener=ScreenerSpec(preset_id="p1"))

    view.set_saved([SavedReport(rep.run, plan, 0, 0.0, 0.0, 0.0)])

    assert view.sheet_values()["Screener"] == "Momentum Price"


def test_details_show_leading_sectors() -> None:
    """UT-GUI-031.099.M09.T01: Report details show the picked sector boxes, or Off."""
    from dataclasses import replace

    from us_swing.backtest.spec import SectorFilterSpec

    rep = saved_report()
    on = replace(rep.plan, sector_filter=SectorFilterSpec(True, ("improving", "leading"), ()))

    off_rows = dict(plan_sections(rep))["UNIVERSE"]
    on_rows = dict(plan_sections(SavedReport(rep.run, on, 0, 0.0, 0.0, 0.0)))["UNIVERSE"]

    assert ("Sector filter", "Off") in off_rows
    assert ("Sector filter", "Longs: Leading, Improving · Shorts: none") in on_rows


def test_details_show_grow_with_pnl() -> None:
    """UT-GUI-031.097.M09.T01: Report details show whether all strategies grow with P&L."""
    from dataclasses import replace

    from us_swing.backtest.spec import AccountSpec

    rep = saved_report()
    on = replace(rep.plan, account=AccountSpec(grow_with_pnl=True))

    off_rows = dict(plan_sections(rep))["MONEY"]
    on_rows = dict(plan_sections(SavedReport(rep.run, on, 0, 0.0, 0.0, 0.0)))["MONEY"]

    assert ("Grow with P&L", "Each strategy's own setting") in off_rows
    assert ("Grow with P&L", "All strategies") in on_rows


def test_details_show_top_sectors() -> None:
    """UT-GUI-031.100.M09.T01: Report details show a Top sectors setting the old way."""
    from dataclasses import replace

    from us_swing.backtest.spec import SectorFilterSpec

    rep = saved_report()
    top = replace(rep.plan, sector_filter=SectorFilterSpec(True, method="top", range="3M"))

    rows = dict(plan_sections(SavedReport(rep.run, top, 0, 0.0, 0.0, 0.0)))["UNIVERSE"]

    assert ("Sector filter", "Top 3 · 3M · beats RSP") in rows
