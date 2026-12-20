export function BreakdownTable({
  rows,
}: {
  rows: Array<Record<string, unknown>>;
}) {
  return (
    <table className="breakdown-table">
      <tbody>
        {rows.map((row, index) => (
          <tr key={index}>
            {Object.entries(row).map(([key, value]) => (
              <td key={key}><span>{key}</span>: {String(value)}</td>
            ))}
          </tr>
        ))}
      </tbody>
    </table>
  );
}
