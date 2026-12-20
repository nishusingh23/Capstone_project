import { createRoot } from "react-dom/client";

import { Workspace } from "./pages/Workspace";
import "./styles.css";

const root = document.getElementById("root");

if (root) {
  createRoot(root).render(
    <Workspace
      result={{
        executive_summary: "Ask a KPI question to begin.",
        current_value: null,
        comparison_value: null,
        absolute_change: null,
        percentage_change: null,
        generated_sql: "",
        verified_observations: [],
        hypotheses: [],
        supporting_results: [],
      }}
    />,
  );
}
