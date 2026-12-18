import { Bar, BarChart, CartesianGrid, Legend, ResponsiveContainer, Tooltip, XAxis, YAxis } from "recharts";

import { formatNumber, type Matrix } from "./data";

interface Props {
  matrix: Matrix;
  /** Every competitor of the execution, in a fixed order: it decides the colours. */
  competitors: string[];
  unit?: string | null;
}

const colorOf = (competitors: string[], name: string) => {
  const index = competitors.indexOf(name);
  return index >= 0 && index < 8 ? `var(--aui-series-${index + 1})` : "var(--aui-muted)";
};

/** Grouped bars from zero. Missing prices leave a gap; the table below explains them. */
export function PriceComparisonChart({ matrix, competitors, unit }: Props) {
  // Positions, not names, are the keys: Recharts reads a dot in a key as a path.
  const data = matrix.rows.map((row) => ({
    name: row.name,
    values: matrix.competitors.map((c) => row.cells[c]?.value ?? null),
  }));
  const withUnit = (value: unknown) =>
    typeof value === "number" ? `${formatNumber(value)}${unit ? ` ${unit}` : ""}` : "n. d.";

  return (
    <div className="aui-chart" role="img" aria-label="Prix par produit et par concurrent. Les valeurs sont dans le tableau suivant.">
      <ResponsiveContainer width="100%" height={Math.max(260, matrix.rows.length * (matrix.competitors.length * 16 + 22) + 80)}>
        <BarChart data={data} layout="vertical" barGap={2} margin={{ left: 8, right: 24 }}>
          <CartesianGrid horizontal={false} stroke="var(--aui-border)" />
          <XAxis type="number" domain={[0, "auto"]} tickFormatter={formatNumber} stroke="var(--aui-muted)" tickLine={false} fontSize={12} />
          <YAxis type="category" dataKey="name" width={150} stroke="var(--aui-muted)" tickLine={false} fontSize={12} />
          <Tooltip
            formatter={withUnit}
            cursor={{ fill: "var(--aui-hover)" }}
            contentStyle={{ background: "var(--aui-surface)", borderColor: "var(--aui-border)" }}
            itemStyle={{ color: "var(--aui-text)" }}
          />
          <Legend itemSorter={null} formatter={(name) => <span className="aui-legend">{name}</span>} />
          {matrix.competitors.map((name, index) => (
            <Bar
              key={name}
              name={name}
              dataKey={(row: (typeof data)[number]) => row.values[index]}
              fill={colorOf(competitors, name)}
              maxBarSize={14}
              radius={[0, 4, 4, 0]}
              isAnimationActive={false}
            />
          ))}
        </BarChart>
      </ResponsiveContainer>
    </div>
  );
}
