"""
Module: MD-GUI-031.002.M02 — Backtest builder
Parent SRD: SRD-GUI-031.002, SRD-GUI-031.010, SRD-GUI-031.020, SRD-GUI-031.030,
            SRD-GUI-031.060, SRD-GUI-031.072, SRD-GUI-031.073

Run plan fields, laid out as five setup pages (Run, Stocks, Screener, Strategies,
Account) of titled cards for the setup window. It only reads fields into a
``RunPlan``; estimating and running live in ``backtest.service``.
"""
from __future__ import annotations

import datetime
import re
from collections.abc import Mapping, Sequence
from typing import Any

from PyQt6.QtCore import QDate, QModelIndex, QStringListModel, Qt, pyqtSignal
from PyQt6.QtWidgets import (
    QAbstractItemView,
    QCheckBox,
    QComboBox,
    QCompleter,
    QDateEdit,
    QDoubleSpinBox,
    QFrame,
    QGridLayout,
    QLabel,
    QLineEdit,
    QListWidget,
    QListWidgetItem,
    QSpinBox,
    QStackedWidget,
    QTableWidget,
    QTableWidgetItem,
    QVBoxLayout,
    QWidget,
)

from us_swing.backtest.spec import (
    AccountSpec,
    CostSpec,
    QUADRANTS,
    SECTOR_METHODS,
    Period,
    RunPlan,
    ScreenerSpec,
    SectorFilterSpec,
    StrategySpec,
    UniverseSpec,
)
from us_swing.backtest.universe import UniverseRecord
from us_swing.core.backtest_bridge import PresetInfo
from us_swing.core.dates import QT_DATE_FMT, show_date
from us_swing.gui.screener_views import ChipGroup
from us_swing.gui.theme import C

SECTIONS = (("run", "Run"), ("stocks", "Stocks"), ("screener", "Screener"),
            ("strategies", "Strategies"), ("account", "Account"))
_MAX_TOP_N = 50
_MAX_STRATEGY_ROWS = 12
_LABEL_W = 160
_FIELD_W = 140
_MODE_TEXT = {"sp500": "S&P 500", "sector": "Sectors", "names": "Names"}
_NO_SCREENER_NOTE = "Every stock in Stocks is used every day, A to Z"
_NO_SCREENER_TEXT = "None · every stock every day"
_FIRST_DAY = datetime.date(2000, 1, 1)
_BOX_TIPS = {
    "leading": "Stronger than RSP and still gaining",
    "improving": "Weaker than RSP but gaining",
    "weakening": "Stronger than RSP but losing pace",
    "lagging": "Weaker than RSP and still losing",
}
_BOX_COLOURS = {"leading": C.GREEN, "improving": C.BLUE, "weakening": C.YELLOW,
                "lagging": C.RED}


def _pydate(day: QDate) -> datetime.date:
    return datetime.date(day.year(), day.month(), day.day())


def _qdate(day: datetime.date) -> QDate:
    return QDate(day.year, day.month, day.day)


def _names(text: str) -> tuple[str, ...]:
    return tuple(dict.fromkeys(n.upper() for n in re.split(r"[\s,]+", text) if n))


class _NameCompleter(QCompleter):
    """Suggests stock symbols for the last name typed in a comma separated list."""

    def __init__(self, edit: QLineEdit) -> None:
        super().__init__(QStringListModel(edit), edit)
        self.setCaseSensitivity(Qt.CaseSensitivity.CaseInsensitive)
        self.setMaxVisibleItems(12)
        self._edit = edit
        edit.setCompleter(self)

    def splitPath(self, path: str | None) -> list[str]:
        return [re.split(r"[\s,]+", path or "")[-1]]

    def pathFromIndex(self, index: QModelIndex) -> str:
        text = self._edit.text()
        head = text[: len(text) - len(self.splitPath(text)[0])]
        return head + super().pathFromIndex(index)


def _key_label(text: str) -> QLabel:
    label = QLabel(text)
    label.setObjectName("details_key")
    return label


def card(title: str, help_text: str, rows: Sequence[tuple[str | None, QWidget]]) -> QFrame:
    """Titled card with one help line and label-left / control-right rows (SRD-GUI-031.072).

    A row whose label is ``None`` spans the whole card width.
    """
    frame = QFrame()
    frame.setObjectName("settings_card")
    body = QVBoxLayout(frame)
    body.setContentsMargins(12, 10, 12, 12)
    body.setSpacing(4)
    head = QLabel(title)
    head.setObjectName("data_summary")
    body.addWidget(head)
    if help_text:
        help_label = _key_label(help_text)
        help_label.setWordWrap(True)
        body.addWidget(help_label)
    grid = QGridLayout()
    grid.setContentsMargins(0, 6, 0, 0)
    grid.setHorizontalSpacing(12)
    grid.setVerticalSpacing(8)
    grid.setColumnMinimumWidth(0, _LABEL_W)
    grid.setColumnStretch(1, 1)
    for row, (label, field) in enumerate(rows):
        if label is None:
            grid.addWidget(field, row, 0, 1, 2)
            continue
        key = _key_label(label)
        key.setFixedWidth(_LABEL_W)
        grid.addWidget(key, row, 0, Qt.AlignmentFlag.AlignLeft | Qt.AlignmentFlag.AlignTop)
        grid.addWidget(field, row, 1, Qt.AlignmentFlag.AlignLeft)
        field.setProperty("row_label", key)
    body.addLayout(grid)
    return frame


def _page(*cards: QFrame) -> QWidget:
    page = QWidget()
    body = QVBoxLayout(page)
    body.setContentsMargins(0, 0, 0, 0)
    body.setSpacing(10)
    for c in cards:
        body.addWidget(c)
    body.addStretch()
    return page


def _lead_summary(lead: SectorFilterSpec) -> str:
    """Sector filter part of the Stocks line, empty while off."""
    if not lead.enabled:
        return ""
    return f" · top {lead.top_n} sectors" if lead.method == "top" else " · sector filter"


def _show_row(field: QWidget, shown: bool) -> None:
    field.setVisible(shown)
    label = field.property("row_label")
    if isinstance(label, QLabel):
        label.setVisible(shown)


class BacktestBuilder(QWidget):
    """SRD-GUI-031.002 / .010 / .072 — run plan fields; ``changed`` fires on every edit.

    ``pages`` holds one page per section for the setup window.
    """

    changed = pyqtSignal()

    def __init__(self, parent: QWidget | None = None) -> None:
        super().__init__(parent)
        self._name = QLineEdit("Backtest")
        self._name.setFixedWidth(260)
        self._start = self._date_edit()
        self._end = self._date_edit()
        today = QDate.currentDate()
        self._end.setDate(today)
        self._start.setDate(today.addYears(-1))
        self._auto_dates = True
        self._setting_range = False
        self._mode = ChipGroup([("S&&P 500", "sp500"), ("Sectors", "sector"), ("Names", "names")])
        self._mode.setFixedWidth(300)
        self._sectors = QListWidget()
        self._sectors.setObjectName("bt_sectors")
        self._sectors.setFixedSize(300, 220)
        self._names_edit = QLineEdit()
        self._names_edit.setPlaceholderText("AAPL, MSFT, NVDA")
        self._names_edit.setFixedWidth(300)
        self._add = QLineEdit()
        self._add.setPlaceholderText("e.g. SHOP, TSM")
        self._add.setFixedWidth(300)
        self._remove = QLineEdit()
        self._remove.setPlaceholderText("e.g. TSLA")
        self._remove.setFixedWidth(300)
        self._completers = [_NameCompleter(e) for e in (self._names_edit, self._add, self._remove)]
        self._preset = QComboBox()
        self._preset.setFixedWidth(260)
        self._top_n = QSpinBox()
        self._top_n.setRange(0, _MAX_TOP_N)
        self._top_n.setSpecialValueText("All")
        self._top_n.setFixedWidth(_FIELD_W)
        self._source = ChipGroup([("Replay the screener", "replay"), ("Saved lists", "saved"),
                                  ("No screener", "none")])
        self._source.setFixedWidth(420)
        self._saved_count = _key_label("")
        self._saved_text = ""
        self._strategies = QTableWidget(0, 5)
        self._strategies.setObjectName("bt_strategies")
        self._strategies.setHorizontalHeaderLabels(["Use", "Strategy", "Direction",
                                                    "Allocation %", "Per trade %"])
        self._strategies.verticalHeader().setVisible(False)  # type: ignore[union-attr]
        self._strategies.horizontalHeader().setStretchLastSection(True)  # type: ignore[union-attr]
        self._strategies.setEditTriggers(QAbstractItemView.EditTrigger.NoEditTriggers)
        self._strategies.setSelectionMode(QAbstractItemView.SelectionMode.NoSelection)
        self._strategies.setMinimumHeight(180)
        self._capital = self._money(100, 10_000_000, 0, "$ ", 10_000)
        self._grow = QCheckBox("Grow with P&&L")
        self._grow.setToolTip("Each strategy's money grows or shrinks with the profit of its "
                              "closed trades")
        self._loss = self._money(0, 100, 1, "", 10.0)
        self._loss.setSuffix(" %")
        self._loss.setSpecialValueText("Off")
        self._when = QComboBox()
        self._when.addItem("First signal", "first_signal")
        self._when.addItem("Highest score", "highest_score")
        self._when.setFixedWidth(_FIELD_W)
        self._commission = self._money(0, 100, 2, "$ ", 0.0)
        self._slippage = QSpinBox()
        self._slippage.setRange(0, 500)
        self._slippage.setSuffix(" bps")
        self._slippage.setValue(5)
        self._slippage.setFixedWidth(_FIELD_W)
        self._lead = QCheckBox("Only trade in the sectors picked below")
        self._lead_how = ChipGroup([("Map boxes", "boxes"), ("Top sectors", "top")])
        self._lead_how.setFixedWidth(260)
        self._lead_boxes: dict[tuple[str, str], QCheckBox] = {}
        self._lead_grid = self._build_lead_grid()
        self._lead_top = QSpinBox()
        self._lead_top.setRange(1, 11)
        self._lead_top.setValue(SectorFilterSpec().top_n)
        self._lead_top.setFixedWidth(_FIELD_W)
        self._lead_range = QComboBox()
        for text, value in (("1 week", "1W"), ("1 month", "1M"), ("3 months", "3M")):
            self._lead_range.addItem(text, value)
        self._lead_range.setCurrentIndex(self._lead_range.findData(SectorFilterSpec().range))
        self._lead_range.setFixedWidth(_FIELD_W)
        self._lead_beat = QCheckBox("Must beat RSP (longs) / trail RSP (shorts)")
        self._lead_beat.setChecked(True)
        self._lead_stack = QStackedWidget()
        self._lead_stack.addWidget(self._lead_grid)
        self._lead_stack.addWidget(self._build_lead_top())
        self.pages = self._build_pages()

        for edit in (self._name, self._names_edit, self._add, self._remove):
            edit.textChanged.connect(self.changed)
        for date_edit in (self._start, self._end):
            date_edit.dateChanged.connect(self._on_date)
            date_edit.dateChanged.connect(self.changed)
        self._mode.changed.connect(self._on_mode)
        self._sectors.itemChanged.connect(self.changed)
        self._preset.currentIndexChanged.connect(self.changed)
        self._top_n.valueChanged.connect(self.changed)
        self._source.changed.connect(self._on_source)
        self._strategies.itemChanged.connect(self.changed)
        for spin in (self._capital, self._loss, self._commission):
            spin.valueChanged.connect(self.changed)
        self._slippage.valueChanged.connect(self.changed)
        self._when.currentIndexChanged.connect(self.changed)
        self._lead.toggled.connect(self._on_lead)
        for box in self._lead_boxes.values():
            box.toggled.connect(self.changed)
        self._lead_how.changed.connect(self._on_lead)
        self._lead_top.valueChanged.connect(self.changed)
        self._lead_range.currentIndexChanged.connect(self.changed)
        self._lead_beat.toggled.connect(self.changed)
        self._grow.toggled.connect(self.changed)
        self._on_mode()
        self._on_lead()

    def _build_pages(self) -> dict[str, QWidget]:
        """One page of cards per section (SRD-GUI-031.072, .073)."""
        return {
            "run": _page(
                card("Name", "Shown in the Reports list.", [("Run name", self._name)]),
                card("Period", "First and last session to test.",
                     [("From", self._start), ("To", self._end)]),
            ),
            "stocks": _page(
                card("Which stocks", "All S&P 500 stocks, some sectors or your own names.",
                     [("Stock list", self._mode), ("Sectors", self._sectors),
                      ("Names", self._names_edit)]),
                card("Adjust the list", "Optional names to add or leave out, comma separated.",
                     [("Add stocks", self._add), ("Remove stocks", self._remove)]),
                card("Sector filter", "A trade enters only if its sector is picked for its "
                     "side; each strategy's Direction sets long or short. Map boxes uses each "
                     "sector's Rotation Map box; Top sectors ranks sectors against RSP over a "
                     "period. Open trades are not affected.",
                     [(None, self._lead), (None, self._lead_how), (None, self._lead_stack)]),
            ),
            "screener": _page(
                card("Preset", "The screener that makes each day's stock list.",
                     [("Screener preset", self._preset), ("Stocks per day", self._top_n)]),
                card("Source", "Run the screener again, or use the lists the app saved "
                     "(AI picks included).",
                     [("Daily lists", self._source), ("", self._saved_count)]),
            ),
            "strategies": _page(
                card("Strategies", "Tick the live strategies to test. Allocation and per-trade "
                     "% come from Execution.", [(None, self._strategies)]),
            ),
            "account": _page(
                card("Money", "Start values come from the active user's risk settings.",
                     [("Capital", self._capital), ("", self._grow),
                      ("Daily loss stop", self._loss),
                      ("When money short", self._when)]),
                card("Costs", "Added to every fill.",
                     [("Commission per order", self._commission),
                      ("Slippage", self._slippage)]),
            ),
        }

    @staticmethod
    def _money(low: float, high: float, decimals: int, prefix: str, value: float
               ) -> QDoubleSpinBox:
        spin = QDoubleSpinBox()
        spin.setRange(low, high)
        spin.setDecimals(decimals)
        spin.setPrefix(prefix)
        spin.setValue(value)
        spin.setFixedWidth(_FIELD_W)
        return spin

    def _on_date(self) -> None:
        if not self._setting_range:
            self._auto_dates = False

    def set_data_range(self, span: tuple[datetime.date, datetime.date] | None) -> None:
        """Keep From / To inside the saved data; fill them until the user picks (SRD-GUI-031.087).

        ``None`` (no saved data) allows any day from 2000 to today.
        """
        first, last = span or (_FIRST_DAY, datetime.date.today())
        self._setting_range = True
        for edit in (self._start, self._end):
            edit.setDateRange(_qdate(first), _qdate(last))
        if span is not None and self._auto_dates:
            self._end.setDate(_qdate(last))
            self._start.setDate(_qdate(first))
        self._setting_range = False

    def set_account_defaults(self, capital: float) -> None:
        """Start capital from the user's Max capital (SRD-GUI-031.030, .086)."""
        self._capital.setValue(capital)

    @staticmethod
    def _date_edit() -> QDateEdit:
        edit = QDateEdit()
        edit.setCalendarPopup(True)
        edit.setDisplayFormat(QT_DATE_FMT)
        edit.setMinimumDate(_qdate(_FIRST_DAY))
        edit.setMaximumDate(QDate.currentDate())
        edit.setFixedWidth(_FIELD_W)
        return edit

    def _on_mode(self) -> None:
        mode = self._mode.value
        _show_row(self._sectors, mode == "sector")
        _show_row(self._names_edit, mode == "names")
        self.changed.emit()

    def set_universe(self, records: Sequence[UniverseRecord]) -> None:
        """Fill the sector list, keeping ticked sectors ticked, and the name suggestions."""
        symbols = sorted({r.symbol for r in records})
        for completer in self._completers:
            model = completer.model()
            if isinstance(model, QStringListModel):
                model.setStringList(symbols)
        ticked = self._ticked_sectors()
        self._sectors.blockSignals(True)
        self._sectors.clear()
        for sector in sorted({r.sector for r in records if r.sector}):
            item = QListWidgetItem(sector)
            item.setFlags(item.flags() | Qt.ItemFlag.ItemIsUserCheckable)
            item.setCheckState(
                Qt.CheckState.Checked if sector in ticked else Qt.CheckState.Unchecked
            )
            self._sectors.addItem(item)
        self._sectors.blockSignals(False)
        self.changed.emit()

    def set_presets(self, presets: Sequence[PresetInfo]) -> None:
        """Fill the screener picker; weekly presets are marked."""
        current = self._preset.currentData()
        self._preset.blockSignals(True)
        self._preset.clear()
        for info in presets:
            label = info.name if info.timeframe == "1d" else f"{info.name} (weekly)"
            self._preset.addItem(label, info.id)
        index = self._preset.findData(current)
        self._preset.setCurrentIndex(max(index, 0))
        self._preset.blockSignals(False)
        self.changed.emit()

    def set_strategies(self, strategies: Sequence[Mapping[str, Any]]) -> None:
        """SRD-GUI-031.020 / .073 — fill the strategy table, keeping ticked names ticked."""
        self._fill_strategies(strategies, {spec.id for spec in self._ticked_strategies()})
        self.changed.emit()

    def _fill_strategies(self, strategies: Sequence[Mapping[str, Any]], ticked: set[str]) -> None:
        table = self._strategies
        table.blockSignals(True)
        table.setRowCount(len(strategies))
        for row, cfg in enumerate(strategies):
            name, alloc, per = str(cfg["name"]), float(cfg["capital_max"]), float(cfg["per_trade_pct"])
            use = QTableWidgetItem("")
            use.setData(Qt.ItemDataRole.UserRole, (name, alloc, per))
            use.setFlags(Qt.ItemFlag.ItemIsEnabled | Qt.ItemFlag.ItemIsUserCheckable)
            use.setCheckState(Qt.CheckState.Checked if name in ticked else Qt.CheckState.Unchecked)
            table.setItem(row, 0, use)
            direction = str(cfg.get("direction") or "LONG").capitalize()
            for col, text in ((1, name), (2, direction), (3, f"{alloc:g}"), (4, f"{per:g}")):
                table.setItem(row, col, QTableWidgetItem(text))
        table.resizeColumnsToContents()
        self._fit_strategy_rows()
        table.blockSignals(False)

    def _fit_strategy_rows(self) -> None:
        """Grow the table so every strategy shows without scrolling, up to a cap."""
        table = self._strategies
        shown = min(table.rowCount(), _MAX_STRATEGY_ROWS)
        rows_h = sum(table.rowHeight(r) for r in range(shown))
        header_h = table.horizontalHeader().sizeHint().height()  # type: ignore[union-attr]
        table.setMinimumHeight(max(180, header_h + rows_h + 2 * table.frameWidth() + 2))

    def _strategy_rows(self) -> list[tuple[QTableWidgetItem, tuple[str, float, float]]]:
        rows = []
        for row in range(self._strategies.rowCount()):
            item = self._strategies.item(row, 0)
            if item is not None:
                rows.append((item, item.data(Qt.ItemDataRole.UserRole)))
        return rows

    def _ticked_strategies(self) -> tuple[StrategySpec, ...]:
        return tuple(StrategySpec(name, (alloc,), (per,))
                     for item, (name, alloc, per) in self._strategy_rows()
                     if item.checkState() == Qt.CheckState.Checked)

    def _ticked_sectors(self) -> tuple[str, ...]:
        return tuple(
            item.text()
            for i in range(self._sectors.count())
            if (item := self._sectors.item(i)) is not None
            and item.checkState() == Qt.CheckState.Checked
        )

    @property
    def top_n(self) -> int:
        """Stocks per day; 0 means all."""
        return self._top_n.value()

    @property
    def preset_id(self) -> str:
        """The picked screener preset's id."""
        return str(self._preset.currentData() or "")

    def set_saved_days(self, days: Sequence[datetime.date]) -> None:
        """Show how many saved lists the preset has (SRD-GUI-031.060)."""
        self._saved_text = ("No saved lists for this preset" if not days
                            else f"{len(days)} saved days · {show_date(days[0])} → "
                                 f"{show_date(days[-1])}")
        if self._source.value != "none":
            self._saved_count.setText(self._saved_text)

    def _on_source(self) -> None:
        """No screener greys out the preset and stocks per day (SRD-GUI-031.085)."""
        skip = self._source.value == "none"
        self._preset.setEnabled(not skip)
        self._top_n.setEnabled(not skip)
        self._saved_count.setText(_NO_SCREENER_NOTE if skip else self._saved_text)
        self.changed.emit()

    def quick_test(self, preset_id: str, first: datetime.date, last: datetime.date) -> None:
        """S&P 500, the preset, saved lists and their period (SRD-GUI-031.061)."""
        self._mode.buttons[0].click()
        self._preset.setCurrentIndex(max(self._preset.findData(preset_id), 0))
        self._source.buttons[1].click()
        self._start.setDate(_qdate(first))
        self._end.setDate(_qdate(last))

    def _build_lead_grid(self) -> QWidget:
        """Longs / Shorts rows by Rotation Map box columns (SRD-GUI-031.098)."""
        grid_w = QWidget()
        grid = QGridLayout(grid_w)
        grid.setContentsMargins(0, 0, 0, 0)
        grid.setHorizontalSpacing(18)
        default = SectorFilterSpec()
        for col, box in enumerate(QUADRANTS, start=1):
            head = QLabel(box.title())
            head.setToolTip(_BOX_TIPS[box])
            head.setStyleSheet(f"color: {_BOX_COLOURS[box]};")
            grid.addWidget(head, 0, col, Qt.AlignmentFlag.AlignHCenter)
        for row, (side, picked) in enumerate((("longs", default.longs),
                                              ("shorts", default.shorts)), start=1):
            grid.addWidget(QLabel(side.title()), row, 0)
            for col, box in enumerate(QUADRANTS, start=1):
                check = QCheckBox()
                check.setChecked(box in picked)
                check.setToolTip(f"{side.title()} may enter sectors in {box.title()}")
                self._lead_boxes[(side, box)] = check
                grid.addWidget(check, row, col, Qt.AlignmentFlag.AlignHCenter)
        grid.setColumnStretch(len(QUADRANTS) + 1, 1)
        grid.setRowStretch(3, 1)
        return grid_w

    def _build_lead_top(self) -> QWidget:
        """Top N, period and RSP rule for the Top sectors tab (SRD-GUI-031.100)."""
        page = QWidget()
        grid = QGridLayout(page)
        grid.setContentsMargins(0, 0, 0, 0)
        grid.setHorizontalSpacing(12)
        grid.setVerticalSpacing(8)
        grid.setColumnMinimumWidth(0, _LABEL_W)
        grid.setColumnStretch(1, 1)
        for row, (label, field) in enumerate((("Top sectors", self._lead_top),
                                              ("Period", self._lead_range),
                                              ("", self._lead_beat))):
            grid.addWidget(_key_label(label), row, 0)
            grid.addWidget(field, row, 1, Qt.AlignmentFlag.AlignLeft)
        return page

    def _picked(self, side: str) -> tuple[str, ...]:
        return tuple(b for b in QUADRANTS if self._lead_boxes[(side, b)].isChecked())

    def _on_lead(self) -> None:
        on = self._lead.isChecked()
        self._lead_how.setEnabled(on)
        self._lead_stack.setEnabled(on)
        self._lead_stack.setCurrentIndex(1 if self._lead_how.value == "top" else 0)
        self.changed.emit()

    def summaries(self) -> dict[str, str]:
        """One short line per section for the setup menu and the plan line (SRD-GUI-031.070)."""
        plan = self.plan()
        uni, scr, acc = plan.universe, plan.screener, plan.account
        stocks = {"sector": ", ".join(uni.sectors) or "No sector",
                  "names": ", ".join(uni.names[:4]) or "No names"}.get(uni.mode, "S&P 500")
        return {
            "run": f"{plan.name} · {show_date(plan.period.start)} → {show_date(plan.period.end)}",
            "stocks": stocks + _lead_summary(plan.sector_filter),
            "screener": _NO_SCREENER_TEXT if scr.skip else (
                f"{self._preset.currentText() or 'No preset'} · "
                f"{'saved lists' if scr.recorded else 'replay'} · {scr.top_n or 'All'} a day"),
            "strategies": ", ".join(s.id for s in plan.strategies) or "None picked",
            "account": f"${acc.capital[0]:,.0f}{' growing' if acc.grow_with_pnl else ''} · "
                       f"loss stop {acc.max_daily_loss_pct:g}% · "
                       f"${plan.costs.per_order:g} · {plan.costs.slippage_bps:g} bps",
        }

    def load_plan(self, plan: RunPlan) -> None:
        """Put a plan back into the fields (Cancel in the setup window, SRD-GUI-031.074)."""
        self.blockSignals(True)
        self._name.setText(plan.name)
        self._start.setDate(_qdate(plan.period.start))
        self._end.setDate(_qdate(plan.period.end))
        modes = [b for b, v in zip(self._mode.buttons, ("sp500", "sector", "names"), strict=True)
                 if v == plan.universe.mode]
        if modes:
            modes[0].click()
        for i in range(self._sectors.count()):
            item = self._sectors.item(i)
            if item is not None:
                item.setCheckState(Qt.CheckState.Checked if item.text() in plan.universe.sectors
                                   else Qt.CheckState.Unchecked)
        self._names_edit.setText(", ".join(plan.universe.names))
        self._add.setText(", ".join(plan.universe.add))
        self._remove.setText(", ".join(plan.universe.remove))
        self._preset.setCurrentIndex(max(self._preset.findData(plan.screener.preset_id), 0))
        self._top_n.setValue(plan.screener.top_n)
        self._source.buttons[2 if plan.screener.skip else 1 if plan.screener.recorded
                             else 0].click()
        ticked = {s.id for s in plan.strategies}
        for use, (name, _alloc, _per) in self._strategy_rows():
            use.setCheckState(Qt.CheckState.Checked if name in ticked else Qt.CheckState.Unchecked)
        self._capital.setValue(plan.account.capital[0])
        self._grow.setChecked(plan.account.grow_with_pnl)
        self._loss.setValue(plan.account.max_daily_loss_pct)
        self._when.setCurrentIndex(max(self._when.findData(plan.account.when_full), 0))
        self._commission.setValue(plan.costs.per_order)
        self._slippage.setValue(int(plan.costs.slippage_bps))
        lead = plan.sector_filter
        self._lead.setChecked(lead.enabled)
        for (side, box), check in self._lead_boxes.items():
            check.setChecked(box in (lead.longs if side == "longs" else lead.shorts))
        if lead.method in SECTOR_METHODS:
            self._lead_how.buttons[SECTOR_METHODS.index(lead.method)].setChecked(True)
        self._lead_top.setValue(lead.top_n)
        self._lead_range.setCurrentIndex(max(self._lead_range.findData(lead.range), 0))
        self._lead_beat.setChecked(lead.beat_benchmark)
        self.blockSignals(False)
        self._on_mode()
        self._on_lead()

    def plan(self) -> RunPlan:
        """Return the run plan made from the fields."""
        return RunPlan(
            name=self._name.text().strip() or "Backtest",
            period=Period(_pydate(self._start.date()), _pydate(self._end.date())),
            universe=UniverseSpec(
                mode=self._mode.value or "sp500",
                sectors=self._ticked_sectors(),
                names=_names(self._names_edit.text()),
                add=_names(self._add.text()),
                remove=_names(self._remove.text()),
            ),
            screener=ScreenerSpec(
                preset_id=str(self._preset.currentData() or ""),
                top_n=0 if self._source.value == "none" else self._top_n.value(),
                recorded=self._source.value == "saved",
                skip=self._source.value == "none",
            ),
            strategies=self._ticked_strategies(),
            account=AccountSpec(
                capital=(self._capital.value(),),
                grow_with_pnl=self._grow.isChecked(),
                max_daily_loss_pct=self._loss.value(),
                when_full=str(self._when.currentData()),
            ),
            costs=CostSpec(per_order=self._commission.value(),
                           slippage_bps=float(self._slippage.value())),
            sector_filter=SectorFilterSpec(
                enabled=self._lead.isChecked(),
                longs=self._picked("longs"), shorts=self._picked("shorts"),
                method=self._lead_how.value or "boxes", top_n=self._lead_top.value(),
                range=str(self._lead_range.currentData()),
                beat_benchmark=self._lead_beat.isChecked(),
            ),
        )
