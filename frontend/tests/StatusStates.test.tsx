import { renderToStaticMarkup } from "react-dom/server";
import { describe, expect, it } from "vitest";

import { StatusStates } from "../src/components/StatusStates";

describe("status states", () => {
  it("renders loading and provider error states", () => {
    expect(renderToStaticMarkup(<StatusStates state="loading" />)).toContain("Loading");
    expect(renderToStaticMarkup(<StatusStates state="error" message="Provider unavailable" />)).toContain("Provider unavailable");
  });
});
