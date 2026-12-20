# InsightIQ Architecture

```mermaid
flowchart LR
    U[Business Analyst] --> F[React + TypeScript Vite]
    F --> A[FastAPI Investigation Router]
    A --> L[LLMClient]
    L --> P[GitHub Models Provider]
    A --> M[Approved Metadata]
    M --> S[SQLGlot SQL Guard]
    S --> D[Read-only SQLAlchemy MySQL Account]
    D --> K[Deterministic KPI Calculator]
    K --> F
```

The runtime never uses administrative credentials. Generated SQL passes independent
MySQL parsing, statement checks and table/column allowlists before execution.
