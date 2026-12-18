import { useState } from "react";

import "./analytics-ui.css";
import type { ReportFormat } from "./types";

interface Props {
  executionId: string;
  /** Calls the API (M1/M2) and starts the download; must reject when it fails. */
  onDownload: (executionId: string, format: ReportFormat) => Promise<void>;
}

const FORMATS: [ReportFormat, string, string][] = [
  ["pdf", "PDF", "Rapport complet, à lire ou à imprimer"],
  ["xlsx", "Excel", "Indicateurs, constats, limites et sources par feuille"],
  ["csv", "CSV", "Une ligne par indicateur, avec sa traçabilité"],
];

/** Content of the `Reports` tab. */
export function ReportDownloads({ executionId, onDownload }: Props) {
  const [pending, setPending] = useState<ReportFormat | null>(null);
  const [failed, setFailed] = useState<string | null>(null);

  async function download(format: ReportFormat, label: string) {
    setPending(format);
    setFailed(null);
    try {
      await onDownload(executionId, format);
    } catch {
      setFailed(label);
    } finally {
      setPending(null);
    }
  }

  return (
    <div className="aui">
      <h3>Télécharger le rapport</h3>
      <p className="aui-muted">Exécution {executionId}</p>
      <ul className="aui-downloads">
        {FORMATS.map(([format, label, description]) => (
          <li key={format}>
            <button type="button" disabled={pending !== null} onClick={() => download(format, label)}>
              {pending === format ? "Préparation…" : `Télécharger en ${label}`}
            </button>
            <span>{description}</span>
          </li>
        ))}
      </ul>
      {failed && <p role="alert">Le rapport {failed} n'a pas pu être téléchargé. Réessayez.</p>}
    </div>
  );
}
