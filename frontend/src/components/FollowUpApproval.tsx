export function FollowUpApproval({ proposedSql }: { proposedSql: string }) {
  return (
    <section className="follow-up">
      <h2>Follow-up investigation</h2>
      <pre>{proposedSql}</pre>
      <button type="button">Approve and execute</button>
      <button type="button">Decline</button>
    </section>
  );
}
