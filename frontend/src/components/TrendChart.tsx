export function TrendChart({
  points,
}: {
  points: Array<{ month: string; value: number }>;
}) {
  return (
    <section className="trend-chart" aria-label="Monthly trend">
      {points.map((point) => (
        <div key={point.month}>
          <span>{point.month}</span>
          <strong>{point.value}</strong>
        </div>
      ))}
    </section>
  );
}
