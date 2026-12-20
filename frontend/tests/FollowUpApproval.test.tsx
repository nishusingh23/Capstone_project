import { renderToStaticMarkup } from "react-dom/server";
import { describe, expect, it } from "vitest";

import { FollowUpApproval } from "../src/components/FollowUpApproval";

describe("follow-up approval", () => {
  it("requires explicit approval", () => {
    const html = renderToStaticMarkup(
      <FollowUpApproval proposedSql="SELECT region FROM monthly_kpis" />,
    );

    expect(html).toContain("Approve");
  });
});
