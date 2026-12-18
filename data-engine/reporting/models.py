"""Input models for the reporting module.

PROVISIONAL: the shared ``contracts/`` package has no code yet. The envelope below
follows Data Contracts section 4 exactly; the shapes of ``Indicator``, ``Finding``
and ``Limitation`` (and the optional evidence fields) are M6's proposal to M5, see
``REPORT-SPEC.md``. Once ``contracts/`` ships, import the models from there and
delete the duplicates here.
"""

from __future__ import annotations

from datetime import datetime
from enum import Enum
from typing import Literal

from pydantic import BaseModel, ConfigDict, Field, model_validator


class ReportFormat(str, Enum):
    PDF = "pdf"
    CSV = "csv"
    XLSX = "xlsx"
    HTML = "html"


class _Model(BaseModel):
    # Unknown fields are ignored so that an additive contract change by M5
    # does not break report generation.
    model_config = ConfigDict(extra="ignore")


class Evidence(_Model):
    record_id: str
    raw_record_id: str
    source_url: str
    # Proposed, optional:
    source_name: str | None = None
    collected_at: datetime | None = None


class Indicator(_Model):
    key: str
    label: str
    value: float | str | None = None
    unit: str | None = None
    competitor: str | None = None
    product: str | None = None
    note: str | None = None
    evidence_ids: list[str] = Field(default_factory=list)


class Finding(_Model):
    title: str
    description: str
    competitor: str | None = None
    swot: Literal["strength", "weakness", "opportunity", "threat"] | None = None
    confidence: Literal["high", "medium", "low"] | None = None
    evidence_ids: list[str] = Field(default_factory=list)


class Limitation(_Model):
    code: str
    message: str


class AnalysisResult(_Model):
    result_id: str
    project_id: str
    execution_id: str
    config_id: str
    config_version: int
    analysis_type: str
    method_version: str
    generated_at: datetime
    indicators: list[Indicator] = Field(default_factory=list)
    findings: list[Finding] = Field(default_factory=list)
    evidence: list[Evidence] = Field(default_factory=list)
    limitations: list[Limitation] = Field(default_factory=list)

    @model_validator(mode="after")
    def _evidence_ids_must_resolve(self) -> "AnalysisResult":
        """A claim pointing at evidence that is not supplied is not traceable."""
        known = {item.record_id for item in self.evidence}
        cited = {i for item in (*self.indicators, *self.findings) for i in item.evidence_ids}
        missing = sorted(cited - known)
        if missing:
            raise ValueError(f"evidence_ids not found in evidence[]: {', '.join(missing)}")
        return self


class ReportMetadata(_Model):
    """Context that is not part of ``AnalysisResult``; supplied by the caller (M1)."""

    project_name: str
    execution_status: str | None = None
    is_demo: bool = False
