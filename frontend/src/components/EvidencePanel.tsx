export function EvidencePanel({
  verified,
  hypotheses,
}: {
  verified: string[];
  hypotheses: string[];
}) {
  return (
    <div>
      <section className="evidence">
        <h2>Verified observation</h2>
        {verified.length ? (
          <ul>{verified.map((item) => <li key={item}>{item}</li>)}</ul>
        ) : (
          <p>Insufficient evidence to verify a finding.</p>
        )}
      </section>
      <section className="hypothesis">
        <h2>Hypothesis</h2>
        {hypotheses.length ? (
          <ul>{hypotheses.map((item) => <li key={item}>{item}</li>)}</ul>
        ) : (
          <p>No hypothesis is proposed without supporting evidence.</p>
        )}
      </section>
    </div>
  );
}
