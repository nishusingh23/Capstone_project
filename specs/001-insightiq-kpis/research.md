# Research: InsightIQ

## Decision: GitHub Models behind an interchangeable provider protocol

**Decision**: Use an async `LLMClient` protocol with a GitHub Models implementation and fake test implementation.

**Rationale**: This keeps provider SDK calls out of routers, supports offline tests and allows provider substitution.

**Alternatives considered**: Direct SDK calls in routers were rejected for testability and coupling.

## Decision: SQLGlot plus independent allowlists and least-privilege execution

**Decision**: Parse MySQL dialect SQL, reject unsafe statement types, validate table/column allowlists and execute
through a dedicated SELECT-only database account.

**Rationale**: Independent guardrails reduce the impact of parser gaps and prompt injection.

**Alternatives considered**: Database-only privileges alone were rejected because they do not provide clear feedback
or protect the MCP and application tool surfaces consistently.

## Decision: Deterministic KPI calculations in application code

**Decision**: Calculate values and percentage changes from query result rows in a pure Python module.

**Rationale**: Numbers shown to users must be reproducible and must not depend on model arithmetic.

**Alternatives considered**: Returning model-generated numbers was rejected because it cannot be proven against
query evidence.

## Decision: Synthetic monthly aggregate table

**Decision**: Seed at least 24 months across month, region, product category and sales channel with monthly
measures.

**Rationale**: The seeded shape supports trends and breakdown questions while remaining small and reproducible.

**Alternatives considered**: Transaction-level synthetic data was not needed for v1 and adds aggregation complexity.

## Decision: MCP Toolbox used during development only

**Decision**: Configure a distinct read-only MySQL MCP server and verify it by querying the database through MCP
tools. Runtime application execution will use SQLAlchemy.

**Rationale**: MCP provides genuine development inspection evidence while the application keeps a stable runtime
database interface.

**Alternatives considered**: Runtime application calls through MCP were rejected as unnecessary for the primary
architecture.

## Decision: Three-minute primary flow

**Decision**: Preload the March question and seeded demonstration data, with the SQL viewer expandable and the
supporting evidence visible after the primary response.

**Rationale**: It makes the happy path reproducible and keeps the UI focused.

**Alternatives considered**: A generic onboarding journey was rejected for slowing the primary use case.
