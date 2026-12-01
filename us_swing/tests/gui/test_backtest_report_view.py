"""Tests for MD-GUI-031.040.M04 — gui/backtest_report_view.py."""
from __future__ import annotations

import math
import sys
import types
from datetime import date
from pathlib import Path
from typing import Any

import pandas as pd
import pytest

_web_stub = types.ModuleType("PyQt6.QtWebEngineWidgets")
_web_stub.QWebEngineView = object  # type: ignore[attr-defined]
sys.modules.setdefault("PyQt6.QtWebEngineWidgets", _web_stub)

from us_swing.backtest.steps.report import Report, build_report  # noqa: E402
from us_swing.gui.backtest_breakdown import BreakdownView  # noqa: E402
from us_swing.gui.backtest_report_view import ReportView, fmt, skips_text  # noqa: E402

_DAYS = [date(2026, 3, 2), date(2026, 3, 3), date(2026, 4, 1)]


def _report(label: str = "$1,000", pnl: tuple[float, ...] = (30.0, -10.0)) -> Report:
    ts = pd.Timestamp("2026-03-02 15:00", tz="UTC")
    trades = pd.DataFrame({
        "strategy": ["S1", "S2"][:len(pnl)], "symbol": ["AAPL", "MSFT"][:len(pnl)],
        "direction": "LONG", "entry_ts": [ts] * len(pnl), "entry_px": 10.0, "qty": 1,
        "exit_ts": [ts + pd.Timedelta(hours=1)] * len(pnl), "exit_px": 10.0,
        "exit_reason": "strategy", "costs": 0.0, "net_pnl": list(pnl), "mae": 0.0, "mfe": 0.0,
        "score": 1.0, "rank": 1,
    })
    money = pd.DataFrame({"date": _DAYS, "start_capital": 1000.0, "deployed": 0.0,
                          "margin_min": 0.0, "margin_close": 0.0, "open_value": 0.0,
                          "equity": [1030.0, 1020.0, 1000.0 + sum(pnl)]})
    log = pd.DataFrame({"ts": [ts] * 3, "symbol": "AAPL", "strategy": "S1",
                        "decision": ["entered", "entered", "strategy_limit"],
                        "margin_available": 0.0, "strategy_deployed": 0.0})
    bench = pd.Series([1005.0, 1010.0, 1012.0], index=_DAYS)
    return build_report(label, 1000.0, trades, money, log, {"AAPL": "Information Technology"},
                        bench)


@pytest.fixture()
def view(qtbot: Any) -> ReportView:
    widget = ReportView()
    qtbot.addWidget(widget)
    return widget


def test_fmt_kinds() -> None:
    """UT-GUI-031.040.M04.T01: Stat values show as $, %, ratio, days or a dash."""
    assert fmt(-12.5, "usd") == "-$12.50"
    assert fmt(0.125, "pct") == "12.5%"
    assert fmt(1.234, "ratio") == "1.23"
    assert fmt(3.0, "days") == "3 days"
    assert fmt(math.nan, "ratio") == "—"


def test_kpi_row_and_stats(view: ReportView) -> None:
    """UT-GUI-031.040.M04.T02: KPI row and every stat show the selected variant."""
    view.set_reports([_report()])

    assert view.kpi_values["Net P&L"].text() == "$20.00"
    assert view.kpi_values["Win rate"].text() == "50.0%"
    assert set(view.stat_values) == {s.name for s in _report().stats}
    assert view.skips_label.text() == "2 of 3 entry signals were taken"


def test_empty_view(view: ReportView) -> None:
    """UT-GUI-031.040.M04.T03: No report shows dashes and no export."""
    view.set_reports([])

    assert view.kpi_values["Sharpe"].text() == "—"
    assert view.stat_values == {}
    assert not view.export_btn.isEnabled()


def test_chart_gets_benchmark(view: ReportView, qtbot: Any) -> None:
    """UT-GUI-031.041.M04.T01: The chart gets equity, drawdown and benchmark per day."""
    view.set_reports([_report()])
    view.resize(1000, 900)
    view.show()
    qtbot.waitExposed(view)

    assert list(view.chart.daily["benchmark"]) == [1005.0, 1010.0, 1012.0]
    assert not view.chart.grab().isNull()


def test_month_heat_map(view: ReportView) -> None:
    """UT-GUI-031.042.M04.T01: One row per year; March and April filled and coloured."""
    view.set_reports([_report()])
    march, april = view.month_table.item(0, 3), view.month_table.item(0, 4)

    assert view.month_table.rowCount() == 1
    assert (march.text(), april.text()) == ("$20", "$0")  # type: ignore[union-attr]
    assert march.background().color().alpha() > 0  # type: ignore[union-attr]
    assert view.month_table.item(0, 13).text() == "$20"  # type: ignore[union-attr]
    assert view.month_table.horizontalHeaderItem(13).text() == "Total"  # type: ignore[union-attr]


def _breakdown(view: ReportView, qtbot: Any) -> BreakdownView:
    widget = BreakdownView()
    qtbot.addWidget(widget)
    view.report_changed.connect(widget.set_report)
    view.set_reports([_report()])
    return widget


def test_breakdown_group_picker(view: ReportView, qtbot: Any) -> None:
    """UT-GUI-031.062.M04.T01: Breakdown opens on the first chip with more than one group."""
    breakdown = _breakdown(view, qtbot)
    table = breakdown.table

    assert breakdown.by == "sector"
    names = [table.item(r, 0).text() for r in range(table.rowCount())]  # type: ignore[union-attr]
    assert names[0].startswith("Information Technology")
    assert names[1].startswith("Unknown") and names[2] == "All trades"


def test_single_variant_hides_compare(view: ReportView) -> None:
    """UT-GUI-031.044.M04.T01: One variant hides the picker and the compare table."""
    view.set_reports([_report()])

    assert view.variant.isHidden()
    assert view.compare_table.isHidden()


def test_compare_two_variants(view: ReportView) -> None:
    """UT-GUI-031.044.M04.T02: Two variants fill the compare table, one row each."""
    view.set_reports([_report("A"), _report("B", (5.0,))])

    assert view.compare_table.rowCount() == 2
    assert view.compare_table.item(1, 0).text() == "B"  # type: ignore[union-attr]
    view.variant.setCurrentIndex(1)
    assert view.stat_values["Trades"].text() == "1"


def test_tear_sheet_title_notes_and_groups(view: ReportView) -> None:
    """UT-GUI-031.079.M04.T01: Title with context, KPI notes, signal pills and stat groups."""
    view.set_reports([_report()], "Information Technology · 2026-03-02 → 2026-04-01")

    assert view.head.text() == "$1,000"
    assert view.context.text() == "Information Technology · 2026-03-02 → 2026-04-01"
    assert view.kpi_notes["Net P&L"].text() == "ending equity $1,020"
    assert view.kpi_notes["Return"].text().startswith("vs benchmark ")
    assert view.kpi_notes["Win rate"].text() == "1 of 2 trades won"
    pills = [view.signals.itemAt(i).widget() for i in range(view.signals.count())]
    texts = [w.text() for w in pills if w is not None]
    assert "Entries <b>2</b>" in texts and "Strategy limit <b>1</b>" in texts
    assert view.groups.count() == 4
    assert view.stat_values["Max drawdown"].styleSheet().startswith("color: ")


def test_zero_trades_win_rate_note_is_blank() -> None:
    """UT-GUI-031.079.M04.T03: A run with 0 trades (win rate unknown) shows a blank win note."""
    import dataclasses

    from us_swing.backtest.steps.report import Stat
    from us_swing.gui.backtest_report_view import kpi_notes

    rep = _report()
    zero = {"Win rate": math.nan, "Trades": 0.0}
    stats = tuple(Stat(s.name, zero.get(s.name, s.value), s.kind) for s in rep.stats)

    notes = kpi_notes(dataclasses.replace(rep, stats=stats))

    assert notes["Win rate"] == ""


def test_tone_only_for_money() -> None:
    """UT-GUI-031.079.M04.T02: Only money and return values get green or red."""
    from us_swing.backtest.steps.report import Stat
    from us_swing.gui.backtest_report_view import _tone
    from us_swing.gui.theme import C

    assert _tone(Stat("Net P&L", 5.0, "usd")) == C.GREEN
    assert _tone(Stat("Max drawdown", -0.2, "pct")) == C.RED
    assert _tone(Stat("Average MAE", 47.0, "usd")) == C.TEXT
    assert _tone(Stat("Sharpe", 1.6, "ratio")) == C.TEXT


def test_export_csv(view: ReportView, tmp_path: Path) -> None:
    """UT-GUI-031.045.M04.T01: Export writes the stats and trades CSV files."""
    view.set_reports([_report("$1,000 · S1 100%/50%")])

    paths = view.export_to(tmp_path)

    assert [p.name for p in paths] == ["1_000_S1_100_50_stats.csv", "1_000_S1_100_50_trades.csv"]
    assert len(pd.read_csv(paths[1])) == 2
    assert "Sharpe" in set(pd.read_csv(paths[0])["measure"])


def test_export_error_is_logged(view: ReportView, monkeypatch: pytest.MonkeyPatch,
                                caplog: pytest.LogCaptureFixture) -> None:
    """UT-GUI-031.045.M04.T02: A failed export logs a warning instead of crashing."""
    view.set_reports([_report()])
    monkeypatch.setattr("us_swing.gui.backtest_report_view.QFileDialog.getExistingDirectory",
                        lambda *_a: "C:/missing/folder/x")

    view.export_btn.click()

    assert "Could not save the report" in caplog.text


def test_skips_text_without_skips() -> None:
    """UT-GUI-031.040.M04.T04: Only entries gives no "skipped" part."""
    assert skips_text(pd.DataFrame({"decision": ["entered"], "count": [3]})) == "Entries taken 3"


def test_risk_facts(qtbot: Any) -> None:
    """UT-GUI-031.046.M04.T01: Risk panel shows MAE, hold and robustness; no report shows dashes."""
    from us_swing.gui.backtest_report_view import RiskFacts

    facts = RiskFacts()
    qtbot.addWidget(facts)
    facts.set_report(_report())

    assert facts.values["Median hold"].text() == "0.0 days"
    assert fmt(600.0, "hours") == "25.0 days"
    assert fmt(4440.0, "hours") == "185.0 days"
    assert facts.values["P&L without top 5 trades"].text() == "$0.00"
    facts.set_report(None)
    assert facts.values["Average MFE"].text() == "—"


def test_new_group_choices(view: ReportView, qtbot: Any) -> None:
    """UT-GUI-031.062.M04.T02: Chips list every group with counts; single groups are off."""
    breakdown = _breakdown(view, qtbot)
    buttons = {b.text(): b for b in breakdown.chips.buttons}

    assert "Strategy 2" in buttons and buttons["Strategy 2"].isEnabled()
    assert not buttons["Hold time 1"].isEnabled()
    assert buttons["Hold time 1"].toolTip() == "Only one hold time in this run"


def test_heat_map_shown_when_it_applies(view: ReportView) -> None:
    """UT-GUI-031.048.M04.T01: The heat map shows for 2 capitals × 2 per-trade %, else hides."""
    from dataclasses import replace

    base = _report()
    view.set_reports([replace(base, label=f"{c}/{p}", capital=c, per_trade_pct=p)
                      for c in (1000.0, 2000.0) for p in (50.0, 100.0)])

    assert not view.heat_table.isHidden()
    assert view.heat_table.rowCount() == 2
    assert view.heat_table.item(0, 0).text() == "$1,000.00"  # type: ignore[union-attr]
    view.set_reports([_report("A"), _report("B")])
    assert view.heat_table.isHidden()


def test_cards_never_cover_chart_dates(view: ReportView) -> None:
    """UT-GUI-031.041.M04.T02: In a scroll area a tall report grows the page; cards stay below the chart."""
    from PyQt6.QtWidgets import QScrollArea

    view.set_reports([_report()])
    view.month_table.setFixedHeight(400)
    scroll = QScrollArea()
    scroll.setWidget(view)
    scroll.setWidgetResizable(True)
    scroll.resize(1600, 800)
    scroll.show()
    cards = [w for i in range(view.groups.count()) if (w := view.groups.itemAt(i).widget())]

    assert cards and cards[0].y() > view.chart.geometry().bottom()
    assert view.chart.height() >= view.chart.minimumHeight()
    scroll.takeWidget()


def test_not_in_index_yet_chip(view: ReportView) -> None:
    """UT-GUI-031.091.M04.T01: Skips before the Added date show as a "Not in index yet" chip."""
    from dataclasses import replace

    rep = replace(_report(), skips=pd.DataFrame({"decision": ["entered", "not_in_index_yet"],
                                                 "count": [2, 3]}))
    view.set_reports([rep])

    texts = [w.text() for i in range(view.signals.count())
             if (w := view.signals.itemAt(i).widget()) is not None]
    assert "Not in index yet <b>3</b>" in texts
    assert view.skips_label.text() == "2 of 5 entry signals were taken"


def test_sector_chips(view: ReportView) -> None:
    """UT-GUI-031.093.M04.T01: Sector skips show as "Sector box not picked" chips per side."""
    from dataclasses import replace

    rep = replace(_report(), skips=pd.DataFrame(
        {"decision": ["entered", "sector_not_leading", "sector_not_weak"], "count": [1, 4, 2]}))
    view.set_reports([rep])

    texts = [w.text() for i in range(view.signals.count())
             if (w := view.signals.itemAt(i).widget()) is not None]
    assert {"Sector box not picked (long) <b>4</b>",
            "Sector box not picked (short) <b>2</b>"} <= set(texts)


def test_same_stocks_and_edge_rows(view: ReportView) -> None:
    """UT-GUI-031.094.M04.T01: Returns show Same stocks rows and a green or red Edge."""
    from us_swing.gui.theme import C

    view.set_reports([_report()])
    win = view.stat_values["Edge"]
    view.set_reports([_report(pnl=(-30.0, -10.0))])
    loss = view.stat_values["Edge"]

    assert view.stat_values["Same stocks return"].text() == "1.2%"
    assert win.text() == "0.8%" and str(C.GREEN) in win.styleSheet()
    assert loss.text() == "-5.2%" and str(C.RED) in loss.styleSheet()
