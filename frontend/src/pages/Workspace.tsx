import { KpiCards } from "../components/KpiCards";
import { SqlEvidence } from "../components/SqlEvidence";

type InvestigationResult = {
  executive_summary: string;
  current_value: number | null;
  comparison_value: number | null;
  absolute_change: number | null;
  percentage_change: number | null;
  generated_sql: string;
  verified_observations: string[];
  hypotheses: string[];
  supporting_results: Array<Record<string, unknown>>;
};

export function Workspace({ result }: { result: InvestigationResult }) {
  return (
    <main className="workspace">
      <section className="summary">
        <p className="eyebrow">Executive summary</p>
        <h1>{result.executive_summary}</h1>
      </section>

      <KpiCards
        currentValue={result.current_value}
        comparisonValue={result.comparison_value}
        absoluteChange={result.absolute_change}
        percentageChange={result.percentage_change}
      />

      <section className="evidence">
        <h2>Verified observation</h2>
        <ul>{result.verified_observations.map((item) => <li key={item}>{item}</li>)}</ul>
      </section>

      <section className="hypothesis">
        <h2>Hypothesis</h2>
        <ul>{result.hypotheses.map((item) => <li key={item}>{item}</li>)}</ul>
      </section>

      <SqlEvidence
        sql={result.generated_sql}
        supportingResults={result.supporting_results}
      />
    </main>
  );
}
