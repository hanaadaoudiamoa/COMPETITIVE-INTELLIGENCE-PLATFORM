# Shared Contracts (`contracts/`)

> **Status:** Protected Shared Zone (do not edit silently!)  
> **Primary Maintainer:** Member 1 (with PR approval from M3, M4, M5, M6)

## What Lives Here
This package holds the **single source of truth** for all shared Python schemas (`Pydantic v2`), enums, and module interfaces imported by both `backend/` and `data-engine/`:
- `ProjectConfig` (`collection` & `analysis` settings)
- `ExtractedRecord` (M3 output → M4 input)
- `ProcessedRecord` (M4 output → M5 input)
- `AnalysisResult` (M5 output → M6 & Frontend input)
- Shared enums (`ExecutionStatus`, `TaskStatus`, `SourceType`, `AnalysisType`, `ReportFormat`)
- Base interfaces (`BaseConnector`, `BaseProcessor`, `BaseAnalyzer`)

## Strict Rules
1. **Never modify a schema directly inside your feature branch** without notifying affected teammates first.
2. Any change here must follow the change process in [Data Contracts §8](../03-TECHNICAL-SPECIFICATIONS/01-data-contracts.md#8-contract-and-dependency-change-management) and requires a dedicated Pull Request reviewed by consumers.
3. Once updated, M2 must regenerate the TypeScript API client (`frontend/src/api/`) from FastAPI's `/openapi.json`.
