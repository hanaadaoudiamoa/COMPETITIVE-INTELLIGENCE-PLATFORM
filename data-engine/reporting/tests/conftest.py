import json
import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))

from reporting import AnalysisResult, ReportMetadata  # noqa: E402

FIXTURE = Path(__file__).parent / "fixtures" / "analysis_results.json"


@pytest.fixture
def data():
    return json.loads(FIXTURE.read_text(encoding="utf-8"))


@pytest.fixture
def results(data):
    return [AnalysisResult.model_validate(r) for r in data["results"]]


@pytest.fixture
def metadata(data):
    return ReportMetadata.model_validate(data["metadata"])
