"""Render reports. Every function works offline and returns bytes."""

from __future__ import annotations

import csv
import io
import re
import unicodedata
from dataclasses import dataclass
from pathlib import Path
from urllib.parse import urlsplit

from jinja2 import Environment, FileSystemLoader, StrictUndefined
from openpyxl import Workbook
from openpyxl.styles import Alignment, Font, PatternFill
from openpyxl.utils import get_column_letter

from .charts import SERIES_COLORS, price_chart
from .models import AnalysisResult, ReportFormat, ReportMetadata
from .view import SWOT_LABELS, ReportView, build_view

CONTENT_TYPES = {
    ReportFormat.PDF: "application/pdf",
    ReportFormat.CSV: "text/csv; charset=utf-8",
    ReportFormat.XLSX: "application/vnd.openxmlformats-officedocument.spreadsheetml.sheet",
    ReportFormat.HTML: "text/html; charset=utf-8",
}


@dataclass(frozen=True)
class ReportFile:
    filename: str
    content_type: str
    content: bytes


def generate_report(results: list[AnalysisResult], metadata: ReportMetadata, format: ReportFormat | str) -> ReportFile:
    """Generate one report file for one execution."""
    format = ReportFormat(format)
    view = build_view(results, metadata)
    if format is ReportFormat.HTML:
        content = render_html(view).encode("utf-8")
    elif format is ReportFormat.PDF:
        content = _pdf(render_html(view))
    elif format is ReportFormat.XLSX:
        content = _xlsx(results, view)
    else:
        content = _csv(results, metadata)
    name = f"rapport-{_slug(metadata.project_name)}-{_slug(view.execution_id)}.{format.value}"
    return ReportFile(name, CONTENT_TYPES[format], content)


def _slug(text: str) -> str:
    ascii_text = unicodedata.normalize("NFKD", text).encode("ascii", "ignore").decode()
    return re.sub(r"[^a-z0-9]+", "-", ascii_text.lower()).strip("-") or "projet"


# --- HTML and PDF -----------------------------------------------------------


def _is_web_url(url: str) -> bool:
    """URLs come from collected data: only http(s) may become a clickable link."""
    return urlsplit(url).scheme in ("http", "https")


_env = Environment(
    loader=FileSystemLoader(Path(__file__).parent / "templates"),
    autoescape=True,
    undefined=StrictUndefined,
    trim_blocks=True,
    lstrip_blocks=True,
)
_env.tests["web_url"] = _is_web_url


def render_html(view: ReportView) -> str:
    # Beyond the palette, extra competitors share a neutral grey instead of reusing a hue.
    color_of = {
        c: SERIES_COLORS[i] if i < len(SERIES_COLORS) else "#8a8a8a"
        for i, c in enumerate(view.competitors)
    }
    chart = price_chart(view.prices, view.price_unit, color_of) if view.prices else ""
    return _env.get_template("report.html.j2").render(v=view, chart=chart, color_of=color_of, swot_labels=SWOT_LABELS)


def _refuse_fetch(url: str, *args, **kwargs):
    raise ValueError(f"Reports must not load external resources: {url}")


def _pdf(html: str) -> bytes:
    try:
        from weasyprint import HTML
    except OSError as error:
        raise RuntimeError(
            "WeasyPrint cannot find the Pango system library. "
            "See 'PDF on Windows' in data-engine/reporting/README.md."
        ) from error
    return HTML(string=html, url_fetcher=_refuse_fetch).write_pdf()


# --- CSV and Excel ----------------------------------------------------------


def _safe(value):
    """Neutralize scraped text that a spreadsheet would execute as a formula."""
    if isinstance(value, str) and value.lstrip().startswith(("=", "+", "-", "@")):
        return "'" + value
    return value


_INDICATOR_COLUMNS = ["competitor", "product", "key", "label", "value", "unit", "note"]


def _csv(results: list[AnalysisResult], metadata: ReportMetadata) -> bytes:
    buffer = io.StringIO(newline="")
    writer = csv.writer(buffer)
    writer.writerow([
        "project_name", "is_demo", "project_id", "execution_id", "config_id", "config_version", "result_id",
        "analysis_type", "method_version", "generated_at", *_INDICATOR_COLUMNS,
        "record_ids", "raw_record_ids", "source_urls",
    ])
    for r in results:
        known = {e.record_id: e for e in r.evidence}
        for item in r.indicators:
            cited = [known[i] for i in item.evidence_ids]
            writer.writerow([_safe(v) for v in (
                metadata.project_name, metadata.is_demo, r.project_id, r.execution_id, r.config_id, r.config_version,
                r.result_id, r.analysis_type, r.method_version, r.generated_at.isoformat(),
                *(getattr(item, c) for c in _INDICATOR_COLUMNS),
                *(" | ".join(getattr(e, f) for e in cited) for f in ("record_id", "raw_record_id", "source_url")),
            )])
    # The BOM makes Excel read accents correctly.
    return buffer.getvalue().encode("utf-8-sig")


def _add_sheet(book: Workbook, title: str, header: list[str], rows: list[list]) -> None:
    ws = book.create_sheet(title)
    ws.append(header)
    for row in rows:
        ws.append([_safe(v) for v in row])
    for cell in ws[1]:
        cell.font = Font(bold=True, color="FFFFFF")
        cell.fill = PatternFill("solid", fgColor="1F3A5F")
    for index, column in enumerate(ws.columns, 1):
        longest = max(len(str(c.value)) for c in column if c.value is not None)
        ws.column_dimensions[get_column_letter(index)].width = min(longest + 3, 60)
        for cell in column[1:]:
            cell.alignment = Alignment(wrap_text=True, vertical="top")
            if isinstance(cell.value, float):
                cell.number_format = "#,##0.00" if cell.value % 1 else "#,##0"
    ws.freeze_panes = "A2"
    ws.auto_filter.ref = ws.dimensions


def _xlsx(results: list[AnalysisResult], view: ReportView) -> bytes:
    book = Workbook()
    book.remove(book.active)
    number_of = {e.record_id: n for n, e in view.sources}

    def cite(ids: list[str]) -> str:
        return ", ".join(str(n) for n in sorted({number_of[i] for i in ids}))

    meta = view.metadata
    _add_sheet(book, "Synthèse", ["Élément", "Valeur"], [
        ["Projet", meta.project_name],
        ["Données", "Démonstration (fictives)" if meta.is_demo else "Collecte"],
        ["Statut de l'exécution", meta.execution_status or "Non communiqué"],
        ["ID projet", view.project_id],
        ["ID exécution", view.execution_id],
        ["ID configuration", view.config_id],
        ["Version de configuration", str(view.config_version)],
        ["Analyses générées le", view.generated_at.strftime("%d/%m/%Y %H:%M %Z").strip()],
        ["Analyses", ", ".join(f"{t} ({m})" for t, m in view.methods)],
    ])
    _add_sheet(
        book, "Indicateurs",
        ["Concurrent", "Produit", "Clé", "Indicateur", "Valeur", "Unité", "Note", "Analyse", "Sources (n°)"],
        [[*(getattr(i, c) for c in _INDICATOR_COLUMNS), r.analysis_type, cite(i.evidence_ids)]
         for r in results for i in r.indicators],
    )
    _add_sheet(
        book, "Constats",
        ["Titre", "Description", "Concurrent", "SWOT", "Confiance", "Analyse", "Sources (n°)"],
        [[f.title, f.description, f.competitor, SWOT_LABELS.get(f.swot), f.confidence, r.analysis_type, cite(f.evidence_ids)]
         for r in results for f in r.findings],
    )
    _add_sheet(book, "Limites", ["Code", "Message", "Analyse"],
               [[x.code, x.message, r.analysis_type] for r in results for x in r.limitations])
    _add_sheet(
        book, "Sources",
        ["N°", "Source", "URL", "Collecté le", "ID enregistrement", "ID brut"],
        [[n, e.source_name, e.source_url, e.collected_at.strftime("%d/%m/%Y %H:%M") if e.collected_at else None,
          e.record_id, e.raw_record_id] for n, e in view.sources],
    )
    buffer = io.BytesIO()
    book.save(buffer)
    return buffer.getvalue()
