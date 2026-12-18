import type { AnalysisResult, Evidence, Indicator } from "./types";

export interface MatrixCell {
  text: string;
  value: number | null;
  lowest: boolean;
  refs: number[];
}

export interface Matrix {
  competitors: string[];
  rows: { name: string; cells: Record<string, MatrixCell> }[];
}

const numberFormat = new Intl.NumberFormat("fr-FR", { maximumFractionDigits: 2 });

export const formatNumber = (value: number) => numberFormat.format(value);

export function formatValue(item: Indicator): string {
  if (item.value === null || item.value === undefined) return item.note ?? "n. d.";
  const text = typeof item.value === "number" ? formatNumber(item.value) : item.value;
  return item.unit ? `${text} ${item.unit}` : text;
}

const unique = <T,>(values: T[]) => [...new Set(values)];
const isText = (value: string | null | undefined): value is string => Boolean(value);

/** Fixed order over all results, so that a competitor keeps its colour in every view. */
export function listCompetitors(results: AnalysisResult[]): string[] {
  return unique(
    [...results.flatMap((r) => r.indicators), ...results.flatMap((r) => r.findings)]
      .map((item) => item.competitor)
      .filter(isText),
  );
}

/** Numbered sources shared by every section; the same record is listed once. */
export function numberEvidence(results: AnalysisResult[]) {
  const byId = new Map<string, Evidence>();
  for (const item of results.flatMap((r) => r.evidence)) {
    if (!byId.has(item.record_id)) byId.set(item.record_id, item);
  }
  const numbers = new Map([...byId.keys()].map((id, index) => [id, index + 1]));
  const refs = (ids: string[] = []) =>
    unique(ids.map((id) => numbers.get(id)).filter((n): n is number => n !== undefined)).sort((a, b) => a - b);
  return { sources: [...byId.values()], refs };
}

export function buildMatrix(
  items: Indicator[],
  rowName: (item: Indicator) => string,
  competitors: string[],
  refs: (ids?: string[]) => number[],
  markLowest = false,
): Matrix {
  const rows = new Map<string, Record<string, MatrixCell>>();
  for (const item of items) {
    if (!item.competitor) continue;
    const name = rowName(item);
    const cells = rows.get(name) ?? {};
    cells[item.competitor] = {
      text: formatValue(item),
      value: typeof item.value === "number" ? item.value : null,
      lowest: false,
      refs: refs(item.evidence_ids),
    };
    rows.set(name, cells);
  }
  if (markLowest) {
    for (const cells of rows.values()) {
      const values = Object.values(cells).map((c) => c.value).filter((v): v is number => v !== null);
      // "Lowest" only means something when at least two prices can be compared.
      if (values.length < 2) continue;
      const lowest = Math.min(...values);
      for (const cell of Object.values(cells)) cell.lowest = cell.value === lowest;
    }
  }
  return {
    competitors: competitors.filter((c) => [...rows.values()].some((cells) => c in cells)),
    rows: [...rows].map(([name, cells]) => ({ name, cells })),
  };
}

/** Collected URLs are untrusted: only http(s) may become a link. */
export function isWebUrl(url: string): boolean {
  try {
    return ["http:", "https:"].includes(new URL(url).protocol);
  } catch {
    return false;
  }
}
