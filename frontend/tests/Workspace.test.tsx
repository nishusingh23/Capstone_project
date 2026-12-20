import { renderToStaticMarkup } from "react-dom/server";
import { describe, expect, it } from "vitest";

import { Workspace } from "../src/pages/Workspace";

describe("InsightIQ workspace", () => {
  it("renders KPI and evidence labels without hardcoded API results", () => {
    const html = renderToStaticMarkup(
      <Workspace
        result={{
          executive_summary: "Revenue declined.",
          current_value: 800,
          comparison_value: 1000,
          absolute_change: -200,
          percentage_change: -20,
          generated_sql: "SELECT revenue FROM monthly_kpis",
          verified_observations: ["North changed by -150"],
          hypotheses: ["Hypothesis: regional mix changed"],
          supporting_results: [{ region: "North", revenue: 450 }],
        }}
      />,
    );

    expect(html).toContain("Revenue");
    expect(html).toContain("Verified observation");
    expect(html).toContain("Hypothesis");
    expect(html).toContain("SELECT revenue");
  });
});
