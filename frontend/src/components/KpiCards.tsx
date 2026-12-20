type KpiCardsProps = {
  currentValue: number | null;
  comparisonValue: number | null;
  absoluteChange: number | null;
  percentageChange: number | null;
};

export function KpiCards(props: KpiCardsProps) {
  return (
    <section className="kpi-grid" aria-label="KPI values">
      <article><span>Revenue</span><strong>{props.currentValue ?? "-"}</strong></article>
      <article><span>Comparison</span><strong>{props.comparisonValue ?? "-"}</strong></article>
      <article><span>Absolute change</span><strong>{props.absoluteChange ?? "-"}</strong></article>
      <article><span>Percentage change</span><strong>{props.percentageChange == null ? "-" : `${props.percentageChange}%`}</strong></article>
    </section>
  );
}
