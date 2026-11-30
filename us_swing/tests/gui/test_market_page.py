"""Tests for gui/market_page.py (MD-GUI-048.002.M03) and the Dashboard page switch
(MD-GUI-048.001.M01)."""
from __future__ import annotations

import datetime
from types import SimpleNamespace
from unittest.mock import MagicMock, patch

import pytest
from PyQt6.QtCore import QSettings

from us_swing.core.market_breadth import CLOSES_NEEDED, BreadthRow, SectorBreadth
from us_swing.core.stock_context import SECTOR_SYMBOLS
from us_swing.data.models import AccountState
from us_swing.execution.trade_cycle import StrategyPnlSummary
from us_swing.gui.market_page import BreadthCalendar, MarketPage, axis_labels, heat_colour
from us_swing.gui.theme import C


def _closes() -> dict[str, dict[str, float]]:
    start = datetime.date(2026, 6, 1)
    days = [(start + datetime.timedelta(days=i)).isoformat() for i in range(70)]
    flat = {d: 100.0 for d in days}
    rising = {d: 100.0 * 1.0005 ** (i * i) for i, d in enumerate(days)}
    return {"RSP": flat, "XLK": rising, "XLU": flat, "AAPL": rising, "DUK": flat}


def _demo() -> MagicMock:
    demo = MagicMock()
    demo.get_sp500_universe.return_value = [
        SimpleNamespace(symbol="AAPL", name="Apple", sector="Information Technology"),
        SimpleNamespace(symbol="DUK", name="Duke", sector="Utilities"),
        SimpleNamespace(symbol="ODD", name="Odd", sector="Unknown"),
    ]
    demo.get_daily_closes.return_value = _closes()
    return demo


def test_market_page_loads_views(qtbot):
    """UT-GUI-048.002.M03.T01: Refresh fills the calendar, the map and the bars."""
    demo = _demo()
    page = MarketPage(demo)
    qtbot.addWidget(page)
    page.refresh()
    first = demo.get_daily_closes.call_args_list[0].args
    assert first == (("AAPL", "DUK", *SECTOR_SYMBOLS), CLOSES_NEEDED)
    rows = {row.symbol: row for row in page.calendar.data.rows}
    assert rows["XLK"].shares[-1] == 100.0 and rows["XLU"].shares[-1] == 0.0
    assert {t.symbol for t in page.map.trails} == {"XLK", "XLU"}
    assert page.map.step == 9 and page.slider.value() == 9
    assert page.day_lbl.text() == "09-08-2026"
    demo.get_daily_closes.assert_called_with(SECTOR_SYMBOLS, 26)
    assert len(page.sectors.bars) == 2


def test_market_page_no_candles(qtbot):
    """UT-GUI-048.006.M03.T01: No candles leave the views empty and Play off."""
    demo = _demo()
    demo.get_daily_closes.return_value = {}
    page = MarketPage(demo)
    qtbot.addWidget(page)
    page.refresh()
    assert page.calendar.data.days == () and page.map.trails == []
    assert not page.play_btn.isEnabled() and page.day_lbl.text() == ""
    page.resize(600, 400)
    page.show()
    qtbot.waitExposed(page)


def test_play_steps_and_pauses(qtbot):
    """UT-GUI-048.004.M03.T01: Play starts at the first session, steps, and a second click pauses."""
    page = MarketPage(_demo())
    qtbot.addWidget(page)
    page.refresh()
    page.play_btn.click()
    assert page.map.step == 0 and page.play_btn.toolTip() == "Pause"
    assert page.play_btn.text() == ""
    page._on_tick()
    page._on_tick()
    assert page.map.step == 2 and page.slider.value() == 2
    page.play_btn.click()
    assert page.play_btn.toolTip() == "Play" and not page._timer.isActive()
    page.slider.setValue(9)
    page._timer.start()
    page._on_tick()
    assert not page._timer.isActive() and page.map.step == 9


def test_calendar_hover_text_and_colours(qtbot):
    """UT-GUI-048.002.M03.T02: Hover text names sector, date, share and count; colours run red to green."""
    calendar = BreadthCalendar()
    qtbot.addWidget(calendar)
    calendar.set_breadth(SectorBreadth(("2026-11-26", "2026-11-27"), (
        BreadthRow("XLK", "Technology", (40.0, None), (70, 0)),)))
    assert calendar.cell_text(0, 0) == \
        "Technology · 26-11-2026 · 40% of 70 stocks above 20-day average"
    assert calendar.cell_text(0, 1) == "Technology · 27-11-2026 · no stocks"
    calendar.resize(700, 200)
    assert calendar.cell_at(calendar._LABEL_W + 10, 5) == (0, 0)
    assert calendar.cell_at(5, 5) is None
    assert heat_colour(0.0).name() == C.RED.lower()
    assert heat_colour(100.0).name() == C.GREEN.lower()
    assert heat_colour(None).name() == C.OVERLAY.lower()


def test_calendar_axis_dates():
    """UT-GUI-048.007.M03.T01: Every column gets its day; month shows at its first session."""
    days = ("2026-10-29", "2026-10-30", "2026-11-02", "2026-11-03")
    assert axis_labels(days, 30) == [
        (0, "29", "Oct"), (1, "30", ""), (2, "02", "Nov"), (3, "03", "")]
    assert [day for _c, day, _m in axis_labels(days, 15)] == ["29", "", "02", ""]
    assert [month for _c, _d, month in axis_labels(days, 8)] == ["Oct", "", "Nov", ""]


# ── Dashboard page switch (MD-GUI-048.001.M01) ────────────────────────────────

@pytest.fixture()
def settings(tmp_path):
    store = QSettings(str(tmp_path / "dash.ini"), QSettings.Format.IniFormat)
    yield store
    store.clear()


def _panel(qtbot, svc, settings):
    from us_swing.gui.dashboard_panel import DashboardPanel
    with patch("us_swing.gui.dashboard_panel.load_strategies", return_value=[]), \
         patch("us_swing.universe.store.load_sp500", return_value=[]):
        panel = DashboardPanel(svc, settings=settings)
    qtbot.addWidget(panel)
    return panel


def _market_loads(svc: MagicMock) -> int:
    return sum(1 for c in svc.get_daily_closes.call_args_list if c.args[1] == CLOSES_NEEDED)


def _service() -> MagicMock:
    svc = _demo()
    svc.get_users.return_value = [SimpleNamespace(user_id=1, username="trader")]
    svc.get_viewing_uid.return_value = None
    svc.get_positions.return_value = []
    svc.get_all_trades.return_value = []
    svc.get_watchlist_items.return_value = []
    svc.get_market_list_items.return_value = []
    svc.get_equity_curve.return_value = ()
    svc.get_open_symbols_for_strategy.return_value = []
    svc.get_system_config.return_value = SimpleNamespace(market_timezone="US/Eastern")
    svc.get_account_state.return_value = AccountState(
        user_id=1, equity=25_000.0, start_of_day_equity=25_000.0, open_position_value=0.0,
        daily_pnl=0.0, total_cash_value=10_000.0)
    svc.get_strategy_pnl.return_value = StrategyPnlSummary(today=0.0)
    return svc


def test_page_chips_switch_pages(qtbot, settings):
    """UT-GUI-048.001.M01.T01: Market shows the Market page, hides Trading-only buttons, is saved."""
    svc = _service()
    panel = _panel(qtbot, svc, settings)
    assert panel._pages.currentIndex() == 0
    assert not panel._density_chips.isHidden() and not panel._perf_btn.isHidden()
    assert _market_loads(svc) == 0

    panel._page_chips.buttons[1].click()

    assert panel._pages.currentWidget() is panel._market
    assert panel._density_chips.isHidden() and panel._perf_btn.isHidden()
    assert settings.value("page") == "market"
    assert panel._market.map.trails
    panel._page_chips.buttons[0].click()
    assert panel._pages.currentIndex() == 0 and not panel._perf_btn.isHidden()


def test_last_page_remembered(qtbot, settings):
    """UT-GUI-048.001.M01.T02: The Dashboard opens on the page used last."""
    settings.setValue("page", "market")
    panel = _panel(qtbot, _service(), settings)
    assert panel._pages.currentWidget() is panel._market
    assert panel._page_chips.value == "market"


def test_candle_update_refreshes_market_only_when_shown(qtbot, settings):
    """UT-GUI-048.006.M01.T01: A candle update reloads the Market page only while it is shown."""
    svc = _service()
    panel = _panel(qtbot, svc, settings)
    handlers = [c.args[0] for c in svc.candle_db_status_changed.connect.call_args_list]
    for handler in handlers:
        handler({})
    assert _market_loads(svc) == 0
    panel._page_chips.buttons[1].click()
    assert _market_loads(svc) == 1
    for handler in handlers:
        handler({})
    assert _market_loads(svc) == 2
