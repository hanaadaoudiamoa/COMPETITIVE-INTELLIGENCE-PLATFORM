import csv
import html as html_lib
import io
from pathlib import Path

import pytest
from openpyxl import load_workbook
from pydantic import ValidationError

from reporting import AnalysisResult, ReportMetadata, generate_report
from reporting.view import build_view


def html_of(results, metadata):
    return generate_report(results, metadata, "html").content.decode("utf-8")


def minimal(**changes):
    base = dict(result_id="r", project_id="p", execution_id="x", config_id="c", config_version=1,
                analysis_type="future_module", method_version="1", generated_at="2026-12-03T11:00:00Z")
    return AnalysisResult.model_validate(base | changes)


def test_accepts_the_documented_contract_example():
    result = minimal(evidence=[{"record_id": "a", "raw_record_id": "b", "source_url": "https://example.org/page"}])
    html = html_of([result], ReportMetadata(project_name="P"))
    assert "https://example.org/page" in html
    assert "Données de démonstration" not in html


def test_lowest_price_and_missing_price(results, metadata):
    prices = build_view(results, metadata).prices
    rows = dict(prices.rows)
    assert prices.columns == ["SoukPhone", "AtlasMobile", "NovaTel"]
    assert [c.lowest for c in rows["Galaxy S26 128 Go"]] == [False, True, False]
    assert rows["Redmi Note 15 Pro 256 Go"][0].text == "Prix sur demande"
    # A price nobody else publishes is not "the lowest".
    assert not any(c.lowest for c in rows["Pixel 10a 128 Go"])


def test_html_has_every_section_and_provenance(results, metadata):
    raw = html_of(results, metadata)
    text = html_lib.unescape(raw)
    for expected in ("Constats principaux", "Comparaison des prix (MAD)", "Disponibilité", "Vue d'ensemble",
                     "Analyse SWOT", "Limites", "Sources et traçabilité", "Données de démonstration fictives",
                     "uuid-run-demo", "configuration v1", "uuid-raw-001"):
        assert expected in text
    assert raw.count("<path ") == 10  # eleven offers, one without a price


def test_scraped_text_cannot_inject_html_or_links(metadata):
    result = minimal(
        execution_id='x"</style><script>bad()</script>',
        findings=[{"title": "<script>alert(1)</script>", "description": "d", "evidence_ids": ["a"]}],
        evidence=[{"record_id": "a", "raw_record_id": "b", "source_url": "javascript:alert(1)"}],
    )
    html = html_of([result], metadata)
    assert "<script" not in html
    assert 'href="javascript' not in html


def test_spreadsheets_neutralize_formulas(metadata):
    result = minimal(indicators=[{"key": "k", "label": "L", "value": "=1+1", "product": "@SUM(A1)"}])
    rows = list(csv.DictReader(io.StringIO(generate_report([result], metadata, "csv").content.decode("utf-8-sig"))))
    assert (rows[0]["value"], rows[0]["product"]) == ("'=1+1", "'@SUM(A1)")
    book = load_workbook(io.BytesIO(generate_report([result], metadata, "xlsx").content))
    assert all(c.data_type != "f" for ws in book for row in ws.iter_rows() for c in row)


def test_csv_keeps_provenance_and_empty_prices(results, metadata):
    content = generate_report(results, metadata, "csv").content.decode("utf-8-sig")
    rows = list(csv.DictReader(io.StringIO(content)))
    assert len(rows) == sum(len(r.indicators) for r in results)
    missing = next(r for r in rows if r["key"] == "price" and r["note"])
    assert missing["value"] == ""
    assert (missing["record_ids"], missing["raw_record_ids"]) == ("uuid-proc-003", "uuid-raw-003")


def test_xlsx_values_are_numbers(results, metadata):
    book = load_workbook(io.BytesIO(generate_report(results, metadata, "xlsx").content))
    assert book.sheetnames == ["Synthèse", "Indicateurs", "Constats", "Limites", "Sources"]
    assert book["Indicateurs"]["E2"].value == 8990


def test_results_of_different_executions_are_refused(results, metadata):
    other = results[1].model_copy(update={"execution_id": "another-run"})
    with pytest.raises(ValueError, match="execution_id"):
        generate_report([results[0], other], metadata, "html")


def test_empty_report_is_refused(metadata):
    with pytest.raises(ValueError, match="at least one"):
        generate_report([], metadata, "html")


def test_mixed_currencies_are_refused(metadata):
    price = dict(key="price", label="Prix", value=1, product="A")
    result = minimal(indicators=[price | {"competitor": "X", "unit": "MAD"}, price | {"competitor": "Y", "unit": "EUR"}])
    with pytest.raises(ValueError, match="several units"):
        generate_report([result], metadata, "html")


def test_unknown_evidence_is_refused():
    with pytest.raises(ValidationError, match="not found in evidence"):
        minimal(findings=[{"title": "t", "description": "d", "evidence_ids": ["ghost"]}])


def test_unknown_analysis_is_still_reported(metadata):
    result = minimal(indicators=[{"key": "growth", "label": "Croissance", "value": 4.5, "unit": "%"}])
    html = html_of([result], metadata)
    assert "Autres indicateurs" in html and "4,5 %" in html
    assert "Aucune limite" in html and "Aucune source" in html


def test_pdf(results, metadata):
    try:
        import weasyprint  # noqa: F401
    except OSError:
        pytest.skip("Pango is not installed on this machine (see README)")
    report = generate_report(results, metadata, "pdf")
    assert report.filename == "rapport-veille-smartphones-demo-uuid-run-demo.pdf"
    assert report.content.startswith(b"%PDF-")


def test_frontend_uses_the_same_fixture():
    here = Path(__file__).parent / "fixtures" / "analysis_results.json"
    ui = Path(__file__).resolve().parents[3] / "frontend/src/features/analytics-ui/fixtures/analysis_results.json"
    if not ui.exists():
        pytest.skip("frontend/ is not part of this checkout")
    assert here.read_bytes() == ui.read_bytes()
