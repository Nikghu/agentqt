"""
Module: MD-GUI-048.002.M03 — Dashboard Market page
Parent SRD: SRD-GUI-048.002

The Market page of the Dashboard: the Breadth Heat Calendar, the sector Rotation Map
with Play, and the sector move bars. Data comes from the candle database through the
service; the maths lives in core/market_breadth.py.
"""
from __future__ import annotations

import datetime
from typing import Any

from PyQt6.QtCore import QEvent, QPointF, QRectF, Qt, QTimer
from PyQt6.QtGui import QColor, QFont, QHelpEvent, QPainter, QPaintEvent, QPen, QPolygonF
from PyQt6.QtWidgets import (
    QHBoxLayout,
    QLabel,
    QSlider,
    QToolTip,
    QVBoxLayout,
    QWidget,
)

from us_swing.core.market_breadth import (
    CLOSES_NEEDED,
    RotationTrail,
    SectorBreadth,
    rotation_trails,
    sector_breadth,
)
from us_swing.core.stock_context import (
    GICS_TO_ETF,
    RANGE_DAYS,
    SECTOR_SYMBOLS,
    sector_moves,
)
from us_swing.gui.cards import GAP, card, gutter
from us_swing.gui.dashboard_tiles import Tile
from us_swing.gui.icons import icon_button, set_icon
from us_swing.gui.screener_views import ChipGroup
from us_swing.gui.sector_rotation import SectorRotationView
from us_swing.gui.theme import C

_NO_DATA = "No candles yet. Run a candle update to load them."
_PLAY_MS = 450
_TRAIL_COLOURS = ("#89b4fa", "#a6e3a1", "#f9e2af", "#f38ba8", "#cba6f7", "#94e2d5",
                  "#fab387", "#f5c2e7", "#89dceb", "#b4befe", "#bac2de")


def _day(iso: str) -> str:
    return datetime.date.fromisoformat(iso).strftime("%d-%m-%Y")


def _mix(a: QColor, b: QColor, t: float) -> QColor:
    return QColor(round(a.red() + (b.red() - a.red()) * t),
                  round(a.green() + (b.green() - a.green()) * t),
                  round(a.blue() + (b.blue() - a.blue()) * t))


def heat_colour(share: float | None) -> QColor:
    """Red at 0 %, grey at 50 %, green at 100 %; empty sessions use the overlay colour."""
    if share is None:
        return QColor(C.OVERLAY)
    t = min(1.0, max(0.0, share / 100.0))
    mid = QColor(C.OVERLAY2)
    return _mix(QColor(C.RED), mid, t * 2) if t < 0.5 else _mix(mid, QColor(C.GREEN), t * 2 - 1)


def axis_labels(days: tuple[str, ...], cell_w: float) -> list[tuple[int, str, str]]:
    """Column, day number and month name (first session of a month only) per session.

    Narrow columns show every 2nd or 5th day number; month names always show.
    """
    step = 1 if cell_w >= 20 else 2 if cell_w >= 11 else 5
    labels: list[tuple[int, str, str]] = []
    month = 0
    for col, iso in enumerate(days):
        date = datetime.date.fromisoformat(iso)
        new_month = date.month != month
        month = date.month
        labels.append((col, f"{date.day:02d}" if col % step == 0 else "",
                       date.strftime("%b") if new_month else ""))
    return labels


def _empty(painter: QPainter, rect: QRectF) -> None:
    painter.setPen(QColor(C.MUTED))
    painter.drawText(rect, Qt.AlignmentFlag.AlignCenter, _NO_DATA)


class BreadthCalendar(QWidget):
    """Sector × session squares coloured by the share of stocks above their average."""

    _LABEL_W = 150
    _VALUE_W = 46
    _AXIS_H = 32
    _SPACING = 2

    def __init__(self, parent: QWidget | None = None) -> None:
        super().__init__(parent)
        self.setMouseTracking(True)
        self.setMinimumHeight(11 * 15 + self._AXIS_H)
        self.data = SectorBreadth((), ())

    def set_breadth(self, data: SectorBreadth) -> None:
        self.data = data
        self.update()

    def _grid(self) -> tuple[float, float]:
        cols = max(1, len(self.data.days))
        rows = max(1, len(self.data.rows))
        width = self.width() - self._LABEL_W - self._VALUE_W - 2 * 8
        return width / cols, (self.height() - self._AXIS_H) / rows

    def cell_at(self, x: float, y: float) -> tuple[int, int] | None:
        """Row and column under a point, or None outside the squares."""
        if not self.data.days:
            return None
        cell_w, cell_h = self._grid()
        col = int((x - self._LABEL_W - 8) // cell_w)
        row = int(y // cell_h)
        if 0 <= row < len(self.data.rows) and 0 <= col < len(self.data.days) and x >= 0:
            return row, col
        return None

    def cell_text(self, row: int, col: int) -> str:
        """Hover text for one square."""
        line = self.data.rows[row]
        share, count = line.shares[col], line.counts[col]
        day = _day(self.data.days[col])
        if share is None:
            return f"{line.name} · {day} · no stocks"
        return f"{line.name} · {day} · {share:.0f}% of {count} stocks above 20-day average"

    def event(self, e: QEvent | None) -> bool:
        if e is not None and e.type() == QEvent.Type.ToolTip and isinstance(e, QHelpEvent):
            cell = self.cell_at(e.pos().x(), e.pos().y())
            if cell is None:
                QToolTip.hideText()
            else:
                QToolTip.showText(e.globalPos(), self.cell_text(*cell), self)
            return True
        return super().event(e)

    def paintEvent(self, _e: QPaintEvent | None) -> None:
        painter = QPainter(self)
        painter.setRenderHint(QPainter.RenderHint.Antialiasing)
        if not self.data.days:
            _empty(painter, QRectF(self.rect()))
            return
        cell_w, cell_h = self._grid()
        left = self._LABEL_W + 8
        for r, line in enumerate(self.data.rows):
            top = r * cell_h
            painter.setPen(QColor(C.SUBTEXT))
            painter.drawText(QRectF(0, top, self._LABEL_W, cell_h),
                             Qt.AlignmentFlag.AlignRight | Qt.AlignmentFlag.AlignVCenter,
                             line.name)
            painter.setPen(Qt.PenStyle.NoPen)
            for c, share in enumerate(line.shares):
                painter.setBrush(heat_colour(share))
                painter.drawRoundedRect(
                    QRectF(left + c * cell_w, top + 1, cell_w - self._SPACING,
                           cell_h - self._SPACING), 2, 2)
            latest = line.shares[-1]
            painter.setPen(QColor(C.TEXT))
            painter.drawText(QRectF(left + len(line.shares) * cell_w + 6, top,
                                    self._VALUE_W, cell_h),
                             Qt.AlignmentFlag.AlignLeft | Qt.AlignmentFlag.AlignVCenter,
                             "—" if latest is None else f"{latest:.0f}%")
        painter.setPen(QColor(C.MUTED))
        axis_top = len(self.data.rows) * cell_h + 2
        half = self._AXIS_H / 2
        for c, day, month in axis_labels(self.data.days, cell_w):
            x = left + c * cell_w
            if day:
                painter.drawText(QRectF(x, axis_top, cell_w - self._SPACING, half),
                                 Qt.AlignmentFlag.AlignCenter, day)
            if month:
                painter.drawText(QRectF(x, axis_top + half, 60, half),
                                 Qt.AlignmentFlag.AlignLeft | Qt.AlignmentFlag.AlignVCenter,
                                 month)


class RotationMap(QWidget):
    """Sector ETFs by trend (across) and momentum (up), with trails up to ``step``."""

    _PAD = 26

    def __init__(self, parent: QWidget | None = None) -> None:
        super().__init__(parent)
        self.setMinimumSize(320, 240)
        self.days: tuple[str, ...] = ()
        self.trails: list[RotationTrail] = []
        self.step = 0

    def set_trails(self, days: tuple[str, ...], trails: list[RotationTrail]) -> None:
        self.days, self.trails = days, trails
        self.step = max(0, len(days) - 1)
        self.update()

    def set_step(self, step: int) -> None:
        self.step = min(max(0, step), max(0, len(self.days) - 1))
        self.update()

    def _scale(self) -> tuple[float, float]:
        trend = [abs(v - 100) for t in self.trails for v in t.trend]
        momentum = [abs(v - 100) for t in self.trails for v in t.momentum]
        return (max(trend, default=0.0) * 1.15 or 1.0), (max(momentum, default=0.0) * 1.15 or 1.0)

    def paintEvent(self, _e: QPaintEvent | None) -> None:
        painter = QPainter(self)
        painter.setRenderHint(QPainter.RenderHint.Antialiasing)
        area = QRectF(self.rect()).adjusted(self._PAD, 8, -8, -self._PAD)
        if not self.trails:
            _empty(painter, QRectF(self.rect()))
            return
        self._paint_quadrants(painter, area)
        span_x, span_y = self._scale()
        cx, cy = area.center().x(), area.center().y()

        def point(trend: float, momentum: float) -> QPointF:
            return QPointF(cx + (trend - 100) / span_x * area.width() / 2,
                           cy - (momentum - 100) / span_y * area.height() / 2)

        small = QFont(self.font())
        small.setPointSizeF(max(6.5, small.pointSizeF() - 1))
        painter.setFont(small)
        for i, trail in enumerate(self.trails):
            colour = QColor(_TRAIL_COLOURS[i % len(_TRAIL_COLOURS)])
            points = [point(t, m) for t, m in
                      zip(trail.trend[:self.step + 1], trail.momentum[:self.step + 1], strict=True)]
            line = QColor(colour)
            line.setAlpha(170)
            painter.setPen(QPen(line, 1.4))
            painter.drawPolyline(QPolygonF(points))
            painter.setPen(Qt.PenStyle.NoPen)
            painter.setBrush(line)
            for dot in points[:-1]:
                painter.drawEllipse(dot, 1.8, 1.8)
            painter.setBrush(colour)
            painter.drawEllipse(points[-1], 4.5, 4.5)
            painter.setPen(QColor(C.TEXT))
            painter.drawText(points[-1] + QPointF(6, -5), trail.symbol)

    def _paint_quadrants(self, painter: QPainter, area: QRectF) -> None:
        half_w, half_h = area.width() / 2, area.height() / 2
        quads = (("Improving", C.BLUE, 0, 0), ("Leading", C.GREEN, 1, 0),
                 ("Lagging", C.RED, 0, 1), ("Weakening", C.YELLOW, 1, 1))
        for label, hex_colour, qx, qy in quads:
            rect = QRectF(area.left() + qx * half_w, area.top() + qy * half_h, half_w, half_h)
            fill = QColor(hex_colour)
            fill.setAlpha(22)
            painter.fillRect(rect, fill)
            painter.setPen(QColor(hex_colour))
            corner = ((Qt.AlignmentFlag.AlignRight if qx else Qt.AlignmentFlag.AlignLeft)
                      | (Qt.AlignmentFlag.AlignBottom if qy else Qt.AlignmentFlag.AlignTop))
            painter.drawText(rect.adjusted(8, 6, -8, -6), corner, label)
        painter.setPen(QPen(QColor(C.OVERLAY2), 1))
        painter.drawLine(QPointF(area.center().x(), area.top()),
                         QPointF(area.center().x(), area.bottom()))
        painter.drawLine(QPointF(area.left(), area.center().y()),
                         QPointF(area.right(), area.center().y()))
        painter.setPen(QColor(C.MUTED))
        painter.drawText(QRectF(area.left(), area.bottom() + 4, area.width(), 16),
                         Qt.AlignmentFlag.AlignRight, "Trend against RSP →")
        painter.save()
        painter.translate(area.left() - 8, area.bottom())
        painter.rotate(-90)
        painter.drawText(QRectF(0, -14, area.height(), 16), Qt.AlignmentFlag.AlignLeft,
                         "Momentum →")
        painter.restore()


class MarketPage(QWidget):
    """Breadth Heat Calendar, Rotation Map with Play, and sector bars (FO-GUI-048)."""

    def __init__(self, demo: Any, parent: QWidget | None = None) -> None:
        super().__init__(parent)
        self._demo = demo
        gutter(self)
        self.calendar = BreadthCalendar()
        calendar_tile = Tile("Breadth Heat Calendar", self.calendar)
        calendar_tile.set_count("% of each sector's S&P 500 stocks above their 20-day average")

        self.map = RotationMap()
        self.play_btn = icon_button("play", "info", "Play")
        self.play_btn.setFixedWidth(C.BTN_H)
        self.play_btn.clicked.connect(self._on_play)
        self.slider = QSlider(Qt.Orientation.Horizontal)
        self.slider.valueChanged.connect(self._on_slider)
        self.day_lbl = QLabel("")
        self.day_lbl.setStyleSheet(f"color:{C.MUTED};")
        self.day_lbl.setMinimumWidth(80)
        controls = QHBoxLayout()
        controls.setContentsMargins(10, 0, 10, 8)
        controls.addWidget(self.play_btn)
        controls.addWidget(self.slider, 1)
        controls.addWidget(self.day_lbl)
        map_body = QWidget()
        map_box = QVBoxLayout(map_body)
        map_box.setContentsMargins(0, 6, 0, 0)
        map_box.addWidget(self.map, 1)
        map_box.addLayout(controls)
        map_tile = Tile("Rotation Map", map_body)
        map_tile.set_count("trend and momentum against RSP · last 10 sessions")
        self._timer = QTimer(self)
        self._timer.setInterval(_PLAY_MS)
        self._timer.timeout.connect(self._on_tick)

        self.sectors = SectorRotationView()
        self.sector_range = ChipGroup([(key, key) for key in RANGE_DAYS])
        self.sector_range.buttons[1].setChecked(True)
        self.sector_range.changed.connect(self.refresh_bars)
        bars_tile = Tile("Sector Rotation", self.sectors)
        bars_tile.add_tool(self.sector_range)

        for tile in (calendar_tile, map_tile, bars_tile):
            tile.max_btn.hide()
        lower = QHBoxLayout()
        lower.setSpacing(GAP)
        lower.addWidget(card(map_tile), 3)
        lower.addWidget(card(bars_tile), 2)
        box = QVBoxLayout(self)
        box.setContentsMargins(0, 0, 0, 0)
        box.setSpacing(GAP)
        box.addWidget(card(calendar_tile), 2)
        box.addLayout(lower, 3)

    def refresh(self) -> None:
        """Reload every view from the candle database (SRD-GUI-048.006)."""
        sector_of = {r.symbol: GICS_TO_ETF[r.sector] for r in self._demo.get_sp500_universe()
                     if getattr(r, "sector", None) in GICS_TO_ETF}
        closes = self._demo.get_daily_closes((*sorted(sector_of), *SECTOR_SYMBOLS),
                                             CLOSES_NEEDED)
        self.calendar.set_breadth(sector_breadth(closes, sector_of))
        self._stop()
        self.map.set_trails(*rotation_trails(closes))
        self.slider.blockSignals(True)
        self.slider.setRange(0, max(0, len(self.map.days) - 1))
        self.slider.setValue(self.map.step)
        self.slider.blockSignals(False)
        self._show_day()
        self.refresh_bars()

    def refresh_bars(self) -> None:
        days = RANGE_DAYS[self.sector_range.value or "1M"]
        closes = self._demo.get_daily_closes(SECTOR_SYMBOLS, days + 5)
        self.sectors.show_moves(*sector_moves(closes, days))

    def _show_day(self) -> None:
        days = self.map.days
        self.day_lbl.setText(_day(days[self.map.step]) if days else "")
        self.play_btn.setEnabled(len(days) > 1)
        self.slider.setEnabled(len(days) > 1)

    def _on_slider(self, value: int) -> None:
        self.map.set_step(value)
        self._show_day()

    def _on_play(self) -> None:
        if self._timer.isActive():
            self._stop()
            return
        self.slider.setValue(0)
        self._show_play(False)
        self._timer.start()

    def _on_tick(self) -> None:
        if self.slider.value() >= self.slider.maximum():
            self._stop()
            return
        self.slider.setValue(self.slider.value() + 1)

    def _stop(self) -> None:
        self._timer.stop()
        self._show_play(True)

    def _show_play(self, play: bool) -> None:
        tip = "Play" if play else "Pause"
        set_icon(self.play_btn, "play" if play else "pause", "info")
        self.play_btn.setToolTip(tip)
        self.play_btn.setAccessibleName(tip)
