"""Arrange analysis results into the sections of the report (no rendering here)."""

from __future__ import annotations

from dataclasses import dataclass, field
from datetime import datetime

from .models import AnalysisResult, Evidence, Finding, Indicator, ReportMetadata

SWOT_LABELS = {
    "strength": "Forces",
    "weakness": "Faiblesses",
    "opportunity": "Opportunités",
    "threat": "Menaces",
}
EMPTY = "—"


@dataclass
class Cell:
    text: str
    number: float | None = None
    lowest: bool = False
    refs: list[int] = field(default_factory=list)


@dataclass
class Table:
    """Rows (products or metrics) by competitors."""

    columns: list[str]
    rows: list[tuple[str, list[Cell]]]


@dataclass
class ReportView:
    metadata: ReportMetadata
    project_id: str
    execution_id: str
    config_id: str
    config_version: int
    generated_at: datetime
    methods: list[tuple[str, str]]
    competitors: list[str]
    findings: list[tuple[Finding, list[int]]]
    prices: Table | None
    price_unit: str | None
    availability: Table | None
    overview: Table | None
    swot: list[tuple[str, dict[str, list[tuple[Finding, list[int]]]]]]
    other: list[tuple[Indicator, str, list[int]]]
    limitations: list[str]
    sources: list[tuple[int, Evidence]]


def format_number(value: float) -> str:
    """French formatting: narrow no-break space for thousands, comma for decimals."""
    text = f"{value:,.2f}".rstrip("0").rstrip(".")
    return text.replace(",", "\u202f").replace(".", ",")


def format_value(item: Indicator) -> str:
    if item.value is None:
        return item.note or "n. d."
    text = item.value if isinstance(item.value, str) else format_number(item.value)
    return f"{text} {item.unit}" if item.unit else text


def _unique(values) -> list:
    return list(dict.fromkeys(values))


def _table(items: list[Indicator], row_of, competitors: list[str], refs, mark_lowest=False) -> Table | None:
    if not items:
        return None
    cells: dict[tuple[str, str], Cell] = {}
    for item in items:
        key = (row_of(item), item.competitor)
        if key in cells:
            raise ValueError(f"Duplicate indicator '{item.key}' for {key[1]} / {key[0]}")
        number = item.value if isinstance(item.value, float) else None
        cells[key] = Cell(format_value(item), number, refs=refs(item.evidence_ids))
    columns = [c for c in competitors if any(k[1] == c for k in cells)]
    rows = []
    for name in _unique(k[0] for k in cells):
        row = [cells.get((name, c), Cell(EMPTY)) for c in columns]
        numbers = [c.number for c in row if c.number is not None]
        # "Lowest" only means something when at least two prices can be compared.
        if mark_lowest and len(numbers) > 1:
            for cell in row:
                cell.lowest = cell.number == min(numbers)
        rows.append((name, row))
    return Table(columns, rows)


def build_view(results: list[AnalysisResult], metadata: ReportMetadata) -> ReportView:
    if not results:
        raise ValueError("A report needs at least one AnalysisResult")
    for name in ("project_id", "execution_id", "config_id", "config_version"):
        if len({getattr(r, name) for r in results}) > 1:
            raise ValueError(f"All results of a report must share the same {name}")

    evidence: dict[str, Evidence] = {}
    for result in results:
        for item in result.evidence:
            evidence.setdefault(item.record_id, item)
    number_of = {record_id: n for n, record_id in enumerate(evidence, 1)}

    def refs(ids: list[str]) -> list[int]:
        return sorted({number_of[i] for i in ids})

    indicators = [i for r in results for i in r.indicators]
    findings = [f for r in results for f in r.findings]
    competitors = _unique(x.competitor for x in (*indicators, *findings) if x.competitor)

    def matrix_items(key: str) -> list[Indicator]:
        return [i for i in indicators if i.key == key and i.competitor and i.product]

    prices = matrix_items("price")
    units = {i.unit for i in prices if i.value is not None}
    if len(units) > 1:
        raise ValueError(f"Prices use several units and cannot be compared: {sorted(map(str, units))}")
    availability = matrix_items("availability")
    overview = [i for i in indicators if i.competitor and not i.product]
    placed = {id(i) for i in (*prices, *availability, *overview)}

    swot = []
    for competitor in _unique(f.competitor for f in findings if f.swot):
        groups = {
            kind: [(f, refs(f.evidence_ids)) for f in findings if f.swot == kind and f.competitor == competitor]
            for kind in SWOT_LABELS
        }
        swot.append((competitor or "Marché", groups))

    first = results[0]
    return ReportView(
        metadata=metadata,
        project_id=first.project_id,
        execution_id=first.execution_id,
        config_id=first.config_id,
        config_version=first.config_version,
        generated_at=max(r.generated_at for r in results),
        methods=_unique((r.analysis_type, r.method_version) for r in results),
        competitors=competitors,
        findings=[(f, refs(f.evidence_ids)) for f in findings if not f.swot],
        prices=_table(prices, lambda i: i.product, competitors, refs, mark_lowest=True),
        price_unit=next(iter(units), None),
        availability=_table(availability, lambda i: i.product, competitors, refs),
        overview=_table(overview, lambda i: i.label, competitors, refs),
        swot=swot,
        other=[(i, format_value(i), refs(i.evidence_ids)) for i in indicators if id(i) not in placed],
        limitations=_unique(item.message for r in results for item in r.limitations),
        sources=list(enumerate(evidence.values(), 1)),
    )
