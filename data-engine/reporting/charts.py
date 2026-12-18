"""Static SVG charts for the printed report (no JavaScript, no image files)."""

from __future__ import annotations

import math

from markupsafe import Markup, escape

from .view import EMPTY, Table, format_number

# Colour-blind-checked order; a competitor keeps its colour everywhere.
SERIES_COLORS = ["#257de0", "#f47230", "#00b894", "#f2a600", "#ee7fac", "#008a17", "#6a4ce2", "#ec4647"]


def _axis(value: float) -> tuple[float, float]:
    """Return a round (maximum, step) for an axis starting at zero."""
    raw = value / 4
    magnitude = 10 ** math.floor(math.log10(raw))
    step = next(m * magnitude for m in (1, 2, 2.5, 5, 10) if m * magnitude >= raw)
    return math.ceil(value / step) * step, step


def price_chart(table: Table, unit: str | None, color_of: dict[str, str]) -> Markup:
    """Horizontal grouped bars from zero. Missing prices are written, never drawn as 0."""
    numbers = [c.number for _, row in table.rows for c in row if c.number is not None]
    if not numbers or max(numbers) <= 0:
        return Markup("")
    width, left, right, bar, gap, pad = 680, 170, 70, 11, 2, 14
    plot = width - left - right
    top_value, step = _axis(max(numbers))

    marks: list[str] = []
    y = 8
    for name, row in table.rows:
        # A product that a competitor does not list takes no space.
        shown = [(c, cell) for c, cell in zip(table.columns, row) if cell.text != EMPTY]
        middle = y + (len(shown) * (bar + gap) - gap) / 2 + 4
        marks.append(f'<text x="{left - 10}" y="{middle}" text-anchor="end">{escape(name)}</text>')
        for competitor, cell in shown:
            if cell.number is None:
                marks.append(f'<text x="{left + 5}" y="{y + bar - 2}">{escape(competitor)} : {escape(cell.text)}</text>')
            else:
                w = cell.number / top_value * plot
                r = min(4, w)
                marks.append(
                    f'<path d="M{left},{y} h{w - r:.1f} q{r},0 {r},{r} v{bar - 2 * r} q0,{r} -{r},{r} h-{w - r:.1f} z" '
                    f'fill="{color_of[competitor]}"/>'
                )
                weight = ' font-weight="bold"' if cell.lowest else ""
                marks.append(f'<text x="{left + w + 5:.1f}" y="{y + bar - 2}"{weight}>{format_number(cell.number)}</text>')
            y += bar + gap
        y += pad
    bottom = y - pad + 6

    grid: list[str] = []
    for index in range(round(top_value / step) + 1):
        tick = index * step
        x = left + tick / top_value * plot
        grid.append(f'<line x1="{x:.1f}" y1="0" x2="{x:.1f}" y2="{bottom}" stroke="#e3e3e3" stroke-width="1"/>')
        grid.append(f'<text x="{x:.1f}" y="{bottom + 14}" text-anchor="middle" font-size="9" fill="#666666">{format_number(tick)}</text>')
    label = escape("Prix par produit et par concurrent" + (f" en {unit}" if unit else ""))
    # Styles are attributes because WeasyPrint does not apply the page's CSS inside an SVG.
    return Markup(
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {width} {bottom + 20}" width="100%" role="img" aria-label="{label}">'
        '<g font-family="Segoe UI, DejaVu Sans, sans-serif" font-size="10" fill="#191919">'
        + "".join(grid) + "".join(marks) + "</g></svg>"
    )
