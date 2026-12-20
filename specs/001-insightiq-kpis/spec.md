# Feature Specification: InsightIQ — Ask Your KPIs

**Feature Branch**: `001-insightiq-kpis`

**Created**: 2026-12-20

**Status**: Draft

**Input**: User description: "Build InsightIQ, an evidence-backed KPI business intelligence chat over a synthetic MySQL monthly KPI dataset"

## User Scenarios & Testing *(mandatory)*

### User Story 1 - Investigate a March Revenue Decline (Priority: P1)

A business analyst asks, "Why did revenue drop in March?" The system identifies the relevant KPI and period,
returns the February and March values, calculates the absolute and percentage change, identifies the regional
contribution, and shows supporting rows and the diagnostic query.

**Why this priority**: This is the primary three-minute demonstration and proves the core text-to-evidence
business journey.

**Independent Test**: Submit the March decline question against the seeded demonstration data and verify that
the response matches the documented expected revenue, change and regional contribution.

**Acceptance Scenarios**:

1. **Given** the synthetic dataset contains a February-to-March decline, **When** the analyst asks why revenue
   dropped in March, **Then** the response shows both KPI values, absolute change and percentage change.
2. **Given** one or more regions contribute to the decline, **When** the analysis completes, **Then** the response
   identifies the leading contributors and labels causal interpretation as a hypothesis.
3. **Given** the supporting query completes, **When** results are presented, **Then** generated SQL and supporting
   evidence are available to the analyst.

---

### User Story 2 - Compare KPI Performance and Break Down Results (Priority: P2)

A manager asks about month-over-month revenue, profit margin, operating cost, orders or customer performance.
The system provides deterministic comparisons and relevant regional or product breakdown charts and tables.

**Why this priority**: It establishes the everyday usability of the assistant beyond the primary March scenario.

**Independent Test**: Submit one supported question for each core KPI and verify each response uses the seeded
data, documented aggregation rules and appropriate comparison period.

**Acceptance Scenarios**:

1. **Given** a supported KPI question, **When** the system retrieves the current and comparison values,
   **Then** it reports both values and the calculated absolute and percentage changes.
2. **Given** the response has a useful dimensional breakdown, **When** it is rendered, **Then** it shows a matching
   table and chart without replacing verified values with model-produced estimates.

---

### User Story 3 - Separate Verified Evidence from Hypotheses (Priority: P2)

An analyst reviews a response and can clearly distinguish facts established by the query from possible explanations
that require further evidence.

**Why this priority**: Preventing correlation or speculation from being presented as proven root cause is a core
trust requirement.

**Independent Test**: Submit a March decline question and inspect the response structure for distinct verified
observation and hypothesis sections.

**Acceptance Scenarios**:

1. **Given** query results support an observation, **When** the response is shown, **Then** the observation is
   labelled as verified and cites the supporting result.
2. **Given** the model proposes a possible cause, **When** the response is shown, **Then** the cause is labelled
   as a hypothesis and never presented as a proven finding.

---

### User Story 4 - Fail Safely on Unsupported or Unsafe Requests (Priority: P1)

A user asks an unsupported question or attempts to influence the system to run a harmful operation. The system
explains the limitation, does not execute write or destructive operations, and preserves the user's question.

**Why this priority**: Safe failure behavior and least-privilege read-only access are mandatory for an enterprise
analytics workflow.

**Independent Test**: Exercise unsupported questions, invalid SQL, provider failure and database failure with
offline fake implementations and destructive SQL examples.

**Acceptance Scenarios**:

1. **Given** a question is not supportable by approved data, **When** it is submitted, **Then** the system
   explains the missing or unsupported information instead of inventing an answer.
2. **Given** generated or user-supplied SQL contains a write, DDL, procedure call or multiple statements,
   **When** validation runs, **Then** the operation is rejected before execution.
3. **Given** the model is unavailable or not configured, **When** an investigation is submitted, **Then** the
   system displays a specific error and retains the user's question.

---

### User Story 5 - Approve Follow-Up Investigation (Priority: P3)

When additional evidence may clarify a finding, the system proposes a follow-up query and asks for explicit human
confirmation before execution.

**Why this priority**: It is a stretch-goal investigation enhancement that must not weaken the default read-only
workflow.

**Independent Test**: Request a follow-up from a successful investigation and verify no query executes until the
user approves it.

**Acceptance Scenarios**:

1. **Given** the system proposes an additional investigative query, **When** the user has not approved it,
   **Then** no database operation occurs.
2. **Given** the user approves the proposed query, **When** it passes validation, **Then** it executes once and
   shows the supporting results.

---

### Edge Cases

- A comparison KPI is zero: percentage change MUST use a documented no-comparison or not-applicable result.
- A query returns no rows: the response MUST explain that no supporting data was available.
- A query returns malformed or incomplete evidence: the response MUST remain partial and must not claim unsupported
  findings.
- A provider returns invalid structured output: the response MUST fail clearly after at most one retry.
- A provider is rate limited or unavailable: the response MUST preserve the question and report the provider-specific
  failure.
- A database timeout or connection failure occurs: the response MUST report an execution failure and never present
  cached or invented numbers.
- SQL references unknown tables or columns: validation MUST reject it before execution.
- A question mixes supported and unsupported concepts: the response MUST answer only the supported portion and
  identify limitations.

## Requirements *(mandatory)*

### Functional Requirements

- **FR-001**: The system MUST accept natural-language business questions and present sample questions.
- **FR-002**: The system MUST identify the requested KPI and relevant dimensions from approved data metadata.
- **FR-003**: The system MUST generate a diagnostic query compatible with the target data dialect.
- **FR-004**: The system MUST validate queries before execution and reject write operations, DDL, procedure calls,
  multiple statements, unsafe side effects, unknown tables or unknown columns.
- **FR-005**: The system MUST execute only approved read-only queries with bounded execution time and result size.
- **FR-006**: The system MUST calculate current value, comparison value, absolute change and percentage change
  deterministically, including a safe zero-divisor rule.
- **FR-007**: The system MUST present a business-friendly executive summary grounded in actual query results.
- **FR-008**: The system MUST separate verified observations from hypotheses and MUST not present hypotheses as
  proven causes.
- **FR-009**: The system MUST show the diagnostic query and supporting query results.
- **FR-010**: The system MUST show relevant tables and charts when the returned dimensions and measures support them.
- **FR-011**: The system MUST offer loading, empty, unsupported, provider-failure and database-failure states.
- **FR-012**: The system MUST provide clear limitations when available data cannot support an answer.
- **FR-013**: The system MUST propose follow-up queries as a stretch feature and execute each only after explicit user
  approval.
- **FR-014**: The system MUST protect credentials and API keys from frontend, logs and source files.
- **FR-015**: The system MUST enforce configurable model token and per-session request limits.
- **FR-016**: The system MUST provide an offline test mode with injected fake model and database implementations.

### Key Entities

- **Monthly KPI Record**: Revenue, operating cost, total orders, customer count, units sold and profit for a month,
  region, product category and sales channel.
- **KPI Definition**: Metric name, unit, aggregation rule and business meaning.
- **Investigation Request**: Business question, optional session identity and requested follow-up state.
- **Investigation Response**: Executive summary, verified observations, hypotheses, supporting evidence, SQL,
  current/comparison values, changes and suggested follow-ups.
- **SQL Validation Result**: Allowed or rejected status plus a user-safe rejection reason.
- **Synthetic Scenario**: A deterministic period or dimension pattern used to test and demonstrate a business result.

## Success Criteria *(mandatory)*

### Measurable Outcomes

- **SC-001**: A user can complete the March revenue decline walkthrough and see all required evidence within three
  minutes.
- **SC-002**: For seeded demonstration data, 100% of automated KPI change assertions match the documented expected
  values and regional contribution.
- **SC-003**: 100% of tested write, DDL, procedure and multiple-statement examples are rejected before database
  execution.
- **SC-004**: Unsupported and insufficient-data questions produce limitation messages in 100% of automated cases
  rather than invented findings.
- **SC-005**: Provider outage, no-key configuration and rate-limit cases each produce distinct messages while
  retaining the submitted question in 100% of offline tests.
- **SC-006**: Invalid provider output is rejected or recovered with at most one retry and no backend exception reaches
  the frontend.
- **SC-007**: Offline backend tests require no live model or external service and complete in under one minute in a
  clean development environment.
- **SC-008**: The follow-up approval path executes zero queries before approval and exactly one approved query after
  validation.

## Assumptions

- Release v1 has no authentication, multi-tenancy or long-term audit history.
- The synthetic dataset covers at least 24 monthly periods and includes the March decline demonstration.
- The target market and role are English-speaking business analysts or managers.
- The primary comparison is February versus March for the demonstration scenario.
- The follow-up approval interface is optional and is implemented only if the core user journey passes.
- Database, provider and network failures are recoverable user states rather than silent fallbacks.
- Synthetic data is the only permitted source for all demonstrations and tests.
