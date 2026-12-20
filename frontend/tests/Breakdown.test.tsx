import { renderToStaticMarkup } from "react-dom/server";
import { describe, expect, it } from "vitest";

import { BreakdownTable } from "../src/components/BreakdownTable";
import { TrendChart } from "../src/components/TrendChart";

describe("breakdown components", () => {
  it("renders regional and monthly evidence", () => {
    const html = renderToStaticMarkup(
      <>
        <TrendChart points={[{ month: "2026-02", value: 1000 }, { month: "2026-03", value: 800 }]} />
        <BreakdownTable rows={[{ region: "North", revenue: 450 }]} />
      </>,
    );

    expect(html).toContain("2026-02");
    expect(html).toContain("North");
  });
});
