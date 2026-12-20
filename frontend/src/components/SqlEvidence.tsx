export function SqlEvidence({
  sql,
  supportingResults,
}: {
  sql: string;
  supportingResults: Array<Record<string, unknown>>;
}) {
  return (
    <>
      <details className="sql-viewer">
        <summary>Generated SQL</summary>
        <pre>{sql}</pre>
      </details>
      <section className="supporting">
        <h2>Supporting evidence</h2>
        <pre>{JSON.stringify(supportingResults, null, 2)}</pre>
      </section>
    </>
  );
}
