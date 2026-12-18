/**
 * PROVISIONAL: replace with the types generated from FastAPI's OpenAPI schema
 * (`frontend/src/api/`) once the `AnalysisResult` contract is published.
 * Same shape as `data-engine/reporting/models.py`.
 */

export type SwotKind = "strength" | "weakness" | "opportunity" | "threat";
export type ReportFormat = "pdf" | "csv" | "xlsx";

export interface Evidence {
  record_id: string;
  raw_record_id: string;
  source_url: string;
  source_name?: string | null;
  collected_at?: string | null;
}

export interface Indicator {
  key: string;
  label: string;
  value?: number | string | null;
  unit?: string | null;
  competitor?: string | null;
  product?: string | null;
  note?: string | null;
  evidence_ids?: string[];
}

export interface Finding {
  title: string;
  description: string;
  competitor?: string | null;
  swot?: SwotKind | null;
  confidence?: "high" | "medium" | "low" | null;
  evidence_ids?: string[];
}

export interface Limitation {
  code: string;
  message: string;
}

export interface AnalysisResult {
  result_id: string;
  project_id: string;
  execution_id: string;
  config_id: string;
  config_version: number;
  analysis_type: string;
  method_version: string;
  generated_at: string;
  indicators: Indicator[];
  findings: Finding[];
  evidence: Evidence[];
  limitations: Limitation[];
}
