import { cleanup, fireEvent, render, screen, waitFor, within } from "@testing-library/react";
import { afterEach, beforeAll, expect, test, vi } from "vitest";

import { buildMatrix, isWebUrl } from "./data";
import fixture from "./fixtures/analysis_results.json";
import { AnalysisView, ReportDownloads, type AnalysisResult } from "./index";

const results = fixture.results as AnalysisResult[];

beforeAll(() => {
  // jsdom has no layout engine; Recharts only needs the observer to exist.
  vi.stubGlobal("ResizeObserver", class { observe() {} unobserve() {} disconnect() {} });
});
afterEach(cleanup);

test("shows every section of the demo execution", () => {
  render(<AnalysisView results={results} isDemo />);
  for (const name of ["Constats principaux", "Comparaison des prix (MAD)", "Disponibilité", "Vue d'ensemble des concurrents", "Analyse SWOT", "Limites", "Sources"]) {
    expect(screen.getByRole("heading", { name })).toBeTruthy();
  }
  expect(screen.getByText(/démonstration fictives/)).toBeTruthy();
  expect(screen.getByText("Prix sur demande")).toBeTruthy();
});

test("marks the lowest price only where prices can be compared", () => {
  render(<AnalysisView results={results} />);
  const price = screen.getByRole("heading", { name: "Comparaison des prix (MAD)" }).parentElement!;
  expect(within(price).getAllByText("le plus bas")).toHaveLength(3);
});

test("a missing price is never turned into zero", () => {
  const matrix = buildMatrix([{ key: "price", label: "Prix", value: null, competitor: "A", product: "P" }], (i) => i.product!, ["A"], () => []);
  expect(matrix.rows[0].cells.A).toMatchObject({ value: null, text: "n. d." });
});

test("does not compare different currencies or executions", () => {
  const price = { key: "price", label: "Prix", product: "P" };
  const mixed = { ...results[0], findings: [], indicators: [
    { ...price, value: 1, unit: "MAD", competitor: "A" }, { ...price, value: 2, unit: "EUR", competitor: "B" },
  ] };
  const { rerender } = render(<AnalysisView results={[mixed]} />);
  expect(screen.getByRole("note")).toBeTruthy();
  expect(screen.queryByText("le plus bas")).toBeNull();
  rerender(<AnalysisView results={[results[0], { ...results[1], execution_id: "other" }]} />);
  expect(screen.getByRole("alert")).toBeTruthy();
});

test("handles an execution without analysis", () => {
  render(<AnalysisView results={[]} />);
  expect(screen.getByText(/Aucune analyse/)).toBeTruthy();
});

test("only web addresses become links", () => {
  expect(isWebUrl("https://example.org")).toBe(true);
  expect(isWebUrl("javascript:alert(1)")).toBe(false);
  expect(isWebUrl("not a url")).toBe(false);
});

test("downloads a report and reports a failure", async () => {
  const onDownload = vi.fn().mockResolvedValueOnce(undefined).mockRejectedValueOnce(new Error("500"));
  render(<ReportDownloads executionId="run-1" onDownload={onDownload} />);
  fireEvent.click(screen.getByRole("button", { name: "Télécharger en PDF" }));
  await waitFor(() => expect(onDownload).toHaveBeenCalledWith("run-1", "pdf"));
  await waitFor(() => expect(screen.getByRole("button", { name: "Télécharger en CSV" })).toHaveProperty("disabled", false));
  expect(screen.queryByRole("alert")).toBeNull();
  fireEvent.click(screen.getByRole("button", { name: "Télécharger en CSV" }));
  expect((await screen.findByRole("alert")).textContent).toContain("CSV");
});
