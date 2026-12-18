import { useMemo } from "react";

import "./analytics-ui.css";
import { buildMatrix, formatValue, listCompetitors, numberEvidence } from "./data";
import { PriceComparisonChart } from "./PriceComparisonChart";
import { ComparisonTable, FindingsList, SourceRefs, SourcesList, SwotGrid } from "./sections";
import type { AnalysisResult } from "./types";

interface Props {
  /** Results of ONE execution. Loading and errors are handled by the page (M2). */
  results: AnalysisResult[];
  isDemo?: boolean;
}

/** Content of the `Analysis` tab. */
export function AnalysisView({ results, isDemo = false }: Props) {
  const view = useMemo(() => {
    const competitors = listCompetitors(results);
    const { sources, refs } = numberEvidence(results);
    const indicators = results.flatMap((r) => r.indicators);
    const findings = results.flatMap((r) => r.findings);
    const prices = indicators.filter((i) => i.key === "price" && i.competitor && i.product);
    const availability = indicators.filter((i) => i.key === "availability" && i.competitor && i.product);
    const overview = indicators.filter((i) => i.competitor && !i.product);
    const placed = new Set([...prices, ...availability, ...overview]);
    return {
      competitors,
      sources,
      refs,
      units: [...new Set(prices.filter((i) => typeof i.value === "number").map((i) => i.unit ?? null))],
      prices,
      availability: buildMatrix(availability, (i) => i.product!, competitors, refs),
      overview: buildMatrix(overview, (i) => i.label, competitors, refs),
      other: indicators.filter((i) => !placed.has(i)),
      findings: findings.filter((f) => !f.swot),
      swot: findings.filter((f) => f.swot),
      limitations: [...new Set(results.flatMap((r) => r.limitations).map((l) => l.message))],
    };
  }, [results]);

  if (results.length === 0) {
    return <div className="aui"><p>Aucune analyse n'est disponible pour cette exécution.</p></div>;
  }
  if (new Set(results.map((r) => r.execution_id)).size > 1) {
    return <div className="aui"><p role="alert">Ces résultats viennent de plusieurs exécutions et ne peuvent pas être comparés ici.</p></div>;
  }

  // Prices in different currencies are neither charted nor ranked.
  const comparable = view.units.length === 1;
  const priceMatrix = buildMatrix(view.prices, (i) => i.product!, view.competitors, view.refs, comparable);
  const first = results[0];

  return (
    <div className="aui">
      {isDemo && <p className="aui-demo"><strong>Données de démonstration fictives.</strong></p>}
      <p className="aui-muted">Exécution {first.execution_id}, configuration v{first.config_version}</p>

      {view.findings.length > 0 && (
        <section><h3>Constats principaux</h3><FindingsList findings={view.findings} refs={view.refs} /></section>
      )}
      {view.prices.length > 0 && (
        <section>
          <h3>{`Comparaison des prix${comparable && view.units[0] ? ` (${view.units[0]})` : ""}`}</h3>
          {comparable && <PriceComparisonChart matrix={priceMatrix} competitors={view.competitors} unit={view.units[0]} />}
          {view.units.length > 1 && <p role="note">Les prix utilisent plusieurs devises : ils ne sont pas comparés.</p>}
          <ComparisonTable matrix={priceMatrix} firstColumn="Produit" />
        </section>
      )}
      {view.availability.rows.length > 0 && (
        <section><h3>Disponibilité</h3><ComparisonTable matrix={view.availability} firstColumn="Produit" /></section>
      )}
      {view.overview.rows.length > 0 && (
        <section><h3>Vue d'ensemble des concurrents</h3><ComparisonTable matrix={view.overview} firstColumn="Indicateur" /></section>
      )}
      {view.swot.length > 0 && (
        <section><h3>Analyse SWOT</h3><SwotGrid findings={view.swot} refs={view.refs} /></section>
      )}
      {view.other.length > 0 && (
        <section>
          <h3>Autres indicateurs</h3>
          <ul>
            {view.other.map((i, index) => (
              <li key={index}>
                {[i.label, i.product, i.competitor].filter(Boolean).join(" – ")} : {formatValue(i)} <SourceRefs refs={view.refs(i.evidence_ids)} />
              </li>
            ))}
          </ul>
        </section>
      )}
      <section>
        <h3>Limites</h3>
        {view.limitations.length > 0
          ? <ul>{view.limitations.map((message) => <li key={message}>{message}</li>)}</ul>
          : <p>Aucune limite n'a été signalée par les analyses.</p>}
      </section>
      <section><h3>Sources</h3><SourcesList sources={view.sources} /></section>
    </div>
  );
}
