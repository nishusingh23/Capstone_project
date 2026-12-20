import { renderToStaticMarkup } from "react-dom/server";
import { describe, expect, it } from "vitest";

import { ChatWorkspace } from "../src/components/ChatWorkspace";

describe("chat workspace", () => {
  it("renders a sample question and chat input", () => {
    const html = renderToStaticMarkup(
      <ChatWorkspace
        messages={[]}
        loading={false}
        onSubmit={() => undefined}
      />,
    );

    expect(html).toContain("Why did revenue drop in March?");
    expect(html).toContain("Ask about revenue");
  });
});
