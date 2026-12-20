import { renderToStaticMarkup } from "react-dom/server";
import { describe, expect, it } from "vitest";

import { EvidencePanel } from "../src/components/EvidencePanel";

describe("evidence panel", () => {
  it("labels verified evidence separately from hypotheses", () => {
    const html = renderToStaticMarkup(
      <EvidencePanel
        verified={["March revenue was 800"]}
        hypotheses={["Regional mix may explain the decline"]}
      />,
    );

    expect(html).toContain("Verified observation");
    expect(html).toContain("Hypothesis");
  });
});
