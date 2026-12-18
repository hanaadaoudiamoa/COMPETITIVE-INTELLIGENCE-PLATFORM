"""Checkpoint 5, file part: the exported formats agree with the analysis results.

Runs the real command line on M6's demo data. Replace INPUT by the output of M5's
analytics module as soon as it exists.
"""

import csv
import io
import json
import subprocess
import sys
from pathlib import Path

import pytest
from openpyxl import load_workbook

ROOT = Path(__file__).resolve().parents[1]
INPUT = ROOT / "data-engine/reporting/tests/fixtures/analysis_results.json"


@pytest.fixture(scope="module")
def files(tmp_path_factory):
    out = tmp_path_factory.mktemp("reports")
    subprocess.run(
        [sys.executable, "-m", "reporting", str(INPUT), "--out", str(out), "--format", "csv", "xlsx", "html"],
        cwd=ROOT / "data-engine", check=True, capture_output=True, timeout=60,
    )
    return {path.suffix[1:]: path for path in out.iterdir()}


def test_every_format_contains_the_same_prices(files):
    results = json.loads(INPUT.read_text(encoding="utf-8"))["results"]
    expected = {
        (i["competitor"], i["product"]): i["value"] for r in results for i in r["indicators"] if i["key"] == "price"
    }
    rows = csv.DictReader(io.StringIO(files["csv"].read_text(encoding="utf-8-sig")))
    from_csv = {(r["competitor"], r["product"]): float(r["value"]) if r["value"] else None for r in rows if r["key"] == "price"}
    sheet = load_workbook(files["xlsx"])["Indicateurs"]
    from_xlsx = {(r[0], r[1]): r[4] for r in sheet.iter_rows(min_row=2, values_only=True) if r[2] == "price"}
    assert from_csv == expected
    assert from_xlsx == expected

    html = files["html"].read_text(encoding="utf-8")
    for price in filter(None, expected.values()):
        assert f"{price:,}".replace(",", "\u202f") in html


def test_report_is_traceable_to_its_execution_and_sources(files):
    results = json.loads(INPUT.read_text(encoding="utf-8"))["results"]
    html = files["html"].read_text(encoding="utf-8")
    assert results[0]["execution_id"] in html
    assert f"configuration v{results[0]['config_version']}" in html
    for item in (e for r in results for e in r["evidence"]):
        assert item["source_url"] in html
        assert item["raw_record_id"] in html
