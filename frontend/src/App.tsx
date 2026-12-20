import { useState } from "react";

import { ChatMessage, ChatWorkspace } from "./components/ChatWorkspace";
import { EvidencePanel } from "./components/EvidencePanel";
import { KpiCards } from "./components/KpiCards";
import { SqlEvidence } from "./components/SqlEvidence";
import { StatusStates } from "./components/StatusStates";

type InvestigationResult = {
  business_question: string;
  executive_summary: string;
  generated_sql: string;
  current_value: number | null;
  comparison_value: number | null;
  absolute_change: number | null;
  percentage_change: number | null;
  verified_observations: string[];
  hypotheses: string[];
  supporting_results: Array<Record<string, unknown>>;
};

export function App() {
  const [messages, setMessages] = useState<ChatMessage[]>([]);
  const [result, setResult] = useState<InvestigationResult | null>(null);
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState<string | null>(null);

  async function submitQuestion(question: string) {
    setMessages((current) => [...current, { role: "user", text: question }]);
    setLoading(true);
    setError(null);

    try {
      const response = await fetch("http://127.0.0.1:8000/api/investigate", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ question }),
      });
      const body = await response.json();
      if (!response.ok) {
        throw new Error(body.error?.message ?? "The investigation could not be completed.");
      }

      setResult(body);
      setMessages((current) => [
        ...current,
        { role: "assistant", text: body.executive_summary },
      ]);
    } catch (caught) {
      const message = caught instanceof Error ? caught.message : "The investigation failed.";
      setError(message);
      setMessages((current) => [...current, { role: "assistant", text: message }]);
    } finally {
      setLoading(false);
    }
  }

  return (
    <div className="app-layout">
      <ChatWorkspace messages={messages} loading={loading} onSubmit={submitQuestion} />
      {loading && (
        <div className="result-layer"><StatusStates state="loading" /></div>
      )}
      {error && !loading && (
        <div className="result-layer"><StatusStates state="error" message={error} /></div>
      )}
      {result && !loading && (
        <section className="result-panel" aria-live="polite">
          <KpiCards
            currentValue={result.current_value}
            comparisonValue={result.comparison_value}
            absoluteChange={result.absolute_change}
            percentageChange={result.percentage_change}
          />
          <EvidencePanel
            verified={result.verified_observations}
            hypotheses={result.hypotheses}
          />
          <SqlEvidence
            sql={result.generated_sql}
            supportingResults={result.supporting_results}
          />
        </section>
      )}
    </div>
  );
}
