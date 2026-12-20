import { type FormEvent, useState } from "react";

export type ChatMessage = {
  role: "user" | "assistant";
  text: string;
};

export function ChatWorkspace({
  messages,
  loading,
  onSubmit,
}: {
  messages: ChatMessage[];
  loading: boolean;
  onSubmit: (question: string) => void;
}) {
  const [question, setQuestion] = useState("");
  const sampleQuestions = [
    "Why did revenue drop in March?",
    "Which region contributed most to the revenue decline?",
    "How did sales perform compared with the previous month?",
    "Which product category has the highest profit margin?",
  ];

  function submit(event: FormEvent) {
    event.preventDefault();
    const trimmed = question.trim();
    if (!trimmed || loading) return;
    onSubmit(trimmed);
    setQuestion("");
  }

  return (
    <section className="chat-shell">
      <aside className="sidebar">
        <div className="brand">
          <span>IQ</span>
          <strong>InsightIQ</strong>
        </div>
        <p className="sidebar-label">Sample questions</p>
        <div className="sample-list">
          {sampleQuestions.map((sample) => (
            <button type="button" key={sample} onClick={() => onSubmit(sample)}>
              {sample}
            </button>
          ))}
        </div>
        {messages.length > 0 && (
          <>
            <p className="sidebar-label">Conversation</p>
            <div className="recent-list">
              {messages.filter((message) => message.role === "user").map((message, index) => (
                <button type="button" key={`${message.text}-${index}`} onClick={() => onSubmit(message.text)}>
                  {message.text}
                </button>
              ))}
            </div>
          </>
        )}
      </aside>

      <main className="chat-main">
        <div className="chat-header">
          <div>
            <p className="eyebrow">Business intelligence workspace</p>
            <h1>Ask Your KPIs</h1>
          </div>
          <span className="status-dot">Synthetic demo</span>
        </div>

        <div className="conversation">
          {messages.length === 0 && (
            <div className="welcome">
              <h2>Start an investigation</h2>
              <p>Ask a KPI question about revenue, profit, cost or regional performance.</p>
            </div>
          )}
          {messages.map((message, index) => (
            <article className={`message ${message.role}`} key={`${message.role}-${index}`}>
              <span>{message.role === "user" ? "You" : "InsightIQ"}</span>
              <p>{message.text}</p>
            </article>
          ))}
        </div>

        <form className="chat-form" onSubmit={submit}>
          <label htmlFor="kpi-question">Ask about revenue, profit, cost or region</label>
          <div>
            <input
              id="kpi-question"
              value={question}
              onChange={(event) => setQuestion(event.target.value)}
              placeholder="Why did revenue drop in March?"
              disabled={loading}
            />
            <button type="submit" disabled={loading || !question.trim()}>
              {loading ? "Investigating..." : "Ask"}
            </button>
          </div>
        </form>
      </main>
    </section>
  );
}
