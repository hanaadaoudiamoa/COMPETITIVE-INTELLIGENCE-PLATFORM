import { isWebUrl, type Matrix } from "./data";
import type { Evidence, Finding, SwotKind } from "./types";

type Refs = (ids?: string[]) => number[];

const CONFIDENCE = { high: "élevée", medium: "moyenne", low: "faible" } as const;
const SWOT: [SwotKind, string][] = [
  ["strength", "Forces"],
  ["weakness", "Faiblesses"],
  ["opportunity", "Opportunités"],
  ["threat", "Menaces"],
];

export const sourceAnchor = (n: number) => `aui-source-${n}`;

export function SourceRefs({ refs }: { refs: number[] }) {
  if (refs.length === 0) return null;
  return (
    <span className="aui-refs">
      {refs.map((n) => (
        <a key={n} href={`#${sourceAnchor(n)}`} aria-label={`Source ${n}`}>[{n}]</a>
      ))}
    </span>
  );
}

export function ComparisonTable({ matrix, firstColumn }: { matrix: Matrix; firstColumn: string }) {
  return (
    <div className="aui-scroll">
      <table>
        <thead>
          <tr>
            <th scope="col">{firstColumn}</th>
            {matrix.competitors.map((c) => <th scope="col" key={c}>{c}</th>)}
          </tr>
        </thead>
        <tbody>
          {matrix.rows.map((row) => (
            <tr key={row.name}>
              <th scope="row">{row.name}</th>
              {matrix.competitors.map((c) => {
                const cell = row.cells[c];
                if (!cell) return <td key={c}>—</td>;
                return (
                  <td key={c} className={cell.lowest ? "aui-lowest" : undefined}>
                    {cell.text}
                    {cell.lowest && <small> le plus bas</small>} <SourceRefs refs={cell.refs} />
                  </td>
                );
              })}
            </tr>
          ))}
        </tbody>
      </table>
    </div>
  );
}

export function FindingsList({ findings, refs }: { findings: Finding[]; refs: Refs }) {
  return (
    <ul className="aui-findings">
      {findings.map((f, index) => (
        <li key={index}>
          <strong>{f.title}</strong>
          <p>{f.description} <SourceRefs refs={refs(f.evidence_ids)} /></p>
          {f.confidence && <small>Confiance : {CONFIDENCE[f.confidence]}</small>}
        </li>
      ))}
    </ul>
  );
}

/** One 2 × 2 grid per competitor. Expects only findings that carry a `swot` value. */
export function SwotGrid({ findings, refs }: { findings: Finding[]; refs: Refs }) {
  const subjects = [...new Set(findings.map((f) => f.competitor ?? null))];
  return (
    <>
      {subjects.map((subject) => (
        <div key={subject ?? ""}>
          <h4>{subject ?? "Marché"}</h4>
          <div className="aui-swot">
            {SWOT.map(([kind, label]) => {
              const items = findings.filter((f) => f.swot === kind && (f.competitor ?? null) === subject);
              return (
                <section key={kind} aria-label={label}>
                  <h5>{label}</h5>
                  {items.length === 0 ? <p className="aui-muted">Aucun constat.</p> : (
                    <ul>
                      {items.map((f, index) => (
                        <li key={index}>{f.title}. {f.description} <SourceRefs refs={refs(f.evidence_ids)} /></li>
                      ))}
                    </ul>
                  )}
                </section>
              );
            })}
          </div>
        </div>
      ))}
    </>
  );
}

export function SourcesList({ sources }: { sources: Evidence[] }) {
  if (sources.length === 0) return <p>Aucune source n'a été fournie : les conclusions ne sont pas vérifiables.</p>;
  return (
    <ol className="aui-sources">
      {sources.map((s, index) => (
        <li key={s.record_id} id={sourceAnchor(index + 1)}>
          {s.source_name && `${s.source_name} : `}
          {isWebUrl(s.source_url)
            ? <a href={s.source_url} target="_blank" rel="noopener noreferrer">{s.source_url}</a>
            : s.source_url}
          {s.collected_at && `, collecté le ${new Date(s.collected_at).toLocaleDateString("fr-FR")}`}
          <small> ({s.record_id})</small>
        </li>
      ))}
    </ol>
  );
}
