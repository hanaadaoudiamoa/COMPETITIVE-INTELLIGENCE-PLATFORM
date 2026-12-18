"""Command line: ``python -m reporting results.json --format pdf html`` (run from data-engine/)."""

import argparse
import json
import sys
from pathlib import Path

from . import AnalysisResult, ReportFormat, ReportMetadata, generate_report


def main() -> int:
    formats = [f.value for f in ReportFormat]
    parser = argparse.ArgumentParser(prog="python -m reporting", description="Generate reports from a JSON file.")
    parser.add_argument("input", type=Path, help='JSON file: {"metadata": {...}, "results": [...]}')
    parser.add_argument("--out", type=Path, default=Path("reports_output"))
    parser.add_argument("--format", nargs="+", choices=formats, default=formats)
    args = parser.parse_args()

    data = json.loads(args.input.read_text(encoding="utf-8"))
    metadata = ReportMetadata.model_validate(data["metadata"])
    results = [AnalysisResult.model_validate(r) for r in data["results"]]
    args.out.mkdir(parents=True, exist_ok=True)
    failed = False
    for name in args.format:
        try:
            report = generate_report(results, metadata, name)
        except RuntimeError as error:
            print(f"{name}: {error}", file=sys.stderr)
            failed = True
            continue
        path = args.out / report.filename
        path.write_bytes(report.content)
        print(path)
    return int(failed)


if __name__ == "__main__":
    sys.exit(main())
