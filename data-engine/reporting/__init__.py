"""M6 reporting: turn ``AnalysisResult`` records into PDF, CSV, Excel and HTML reports.

Public entry point: :func:`generate_report`. It is pure Python (no database, MinIO
or Celery), so the worker owned by M1 decides where the returned bytes are stored.
"""

from .generator import ReportFile, generate_report
from .models import AnalysisResult, ReportFormat, ReportMetadata

__all__ = [
    "AnalysisResult",
    "ReportFile",
    "ReportFormat",
    "ReportMetadata",
    "generate_report",
]
