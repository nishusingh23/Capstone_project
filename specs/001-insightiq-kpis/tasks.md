# Tasks: InsightIQ — Ask Your KPIs

**Input**: Design documents from `/specs/001-insightiq-kpis/`

**Prerequisites**: plan.md, spec.md, research.md, data-model.md, contracts/

**Tests**: Test-first tasks are mandatory for every functional requirement.

## Phase 1: Setup (Shared Infrastructure)

- [X] T001 Create the backend package structure and pytest configuration in `backend/pyproject.toml`.
- [X] T002 [P] Create the React TypeScript Vite package and Vitest configuration in `frontend/package.json`.
- [X] T003 [P] Add development environment templates for provider, database, timeout and limit settings in `.env.example`.
- [X] T004 [P] Add Docker Compose services for MySQL and application development in `docker-compose.yml`.
- [X] T005 [P] Add GitHub Actions CI for backend and frontend gates in `.github/workflows/ci.yml`.

---

## Phase 2: Foundational (Blocking Prerequisites)

**Purpose**: Core infrastructure required before any user story.

- [X] T006 Write fake LLM, database and response fixtures in `backend/tests/conftest.py` covering FR-016.
- [X] T007 Implement validated settings and provider-free startup behavior in `backend/app/config.py` covering FR-014 and FR-015.
- [X] T008 [P] Implement structured error codes and request-ID middleware in `backend/app/errors.py` and `backend/app/logging.py` covering FR-011.
- [X] T009 [P] Implement the `LLMClient` protocol and GitHub Models provider in `backend/app/llm.py` and `backend/app/providers/github_models.py` covering FR-002 and FR-003.
- [X] T010 [P] Implement SQLAlchemy read-only database configuration in `backend/app/database.py` covering FR-005.
- [X] T011 [P] Implement approved metadata and canonical `data-model.md` `KPI Definition.name`, `KPI Definition.display_name`, `KPI Definition.unit`, `KPI Definition.aggregation_rule`, `KPI Definition.business_meaning` and `KPI Definition.formula` fields in `backend/app/metadata.py` covering FR-002.
- [X] T012 Implement schema and SQL validation result models for `data-model.md` `SQL Validation Result.allowed`, `SQL Validation Result.reason`, `SQL Validation Result.statement_count`, `SQL Validation Result.statement_type`, `SQL Validation Result.tables` and `SQL Validation Result.columns` in `backend/app/schemas.py` covering FR-003 and FR-004.
- [X] T013 Implement deterministic KPI calculation for `data-model.md` `KPI Definition.formula` and `Investigation Response.percentage_change` in `backend/app/kpi_calculator.py` covering FR-006.
- [X] T014 Create FastAPI application, health route and API error wiring in `backend/app/main.py` covering FR-011.

**Checkpoint**: Foundation ready; story phases may proceed independently.

---

## Phase 3: User Story 1 - Investigate a March Revenue Decline (Priority: P1) 🎯 MVP

**Goal**: Deliver the primary evidence-backed March decline journey.

**Independent Test**: Submit the March question through `backend/tests/test_investigation.py` and verify expected
February/March values, change and regional contribution against the seeded data.

- [X] T015 [P] [US1] Write KPI calculation tests for normal, negative and division-by-zero changes in `backend/tests/test_kpi_calculator.py` covering FR-006.
- [ ] T016 [P] [US1] Write SQL guard unit tests for SELECT, write, DDL, procedure and multiple statements in `backend/tests/test_sql_guard.py` covering FR-004.
- [ ] T017 [P] [US1] Write the March revenue investigation integration test in `backend/tests/test_investigation.py` covering FR-001, FR-007 and FR-008.
- [ ] T018 [P] [US1] Write `/api/investigate` contract tests in `backend/tests/test_investigation_router.py` covering FR-009 and FR-011.
- [ ] T019 [US1] Implement SQLGlot parsing and independent table/column allowlists for `data-model.md` `SQL Validation Result.allowed`, `SQL Validation Result.statement_count`, `SQL Validation Result.statement_type`, `SQL Validation Result.tables` and `SQL Validation Result.columns` in `backend/app/sql_guard.py` covering FR-004.
- [ ] T020 [US1] Implement the synthetic dataset generator and 24+ month data dictionary for `data-model.md` `Monthly KPI Record.month_start`, `Monthly KPI Record.region`, `Monthly KPI Record.product_category`, `Monthly KPI Record.sales_channel`, `Monthly KPI Record.revenue`, `Monthly KPI Record.operating_cost`, `Monthly KPI Record.total_orders`, `Monthly KPI Record.customer_count`, `Monthly KPI Record.units_sold`, `Monthly KPI Record.profit`, `Synthetic Scenario.name`, `Synthetic Scenario.months`, `Synthetic Scenario.dimensions`, `Synthetic Scenario.expected_values` and `Synthetic Scenario.test_coverage` in `data/generate_synthetic_kpis.py` and `data/data_dictionary.md` covering FR-006.
- [ ] T021 [US1] Implement MySQL schema and initialization SQL for `data-model.md` `Monthly KPI Record.month_start` through `Monthly KPI Record.profit` in `database/schema.sql` covering FR-005.
- [ ] T022 [US1] Implement the investigation orchestration workflow for `data-model.md` `Investigation Request.question`, `Investigation Request.session_id`, `Investigation Response.current_value`, `Investigation Response.comparison_value`, `Investigation Response.absolute_change`, `Investigation Response.percentage_change`, `Investigation Response.supporting_results` and `Investigation Response.hypotheses` in `backend/app/investigation.py` covering FR-002, FR-003, FR-005 and FR-007.
- [ ] T023 [US1] Implement thin `/api/investigate` and health routes in `backend/app/routers/investigation.py` covering FR-001 and FR-011.
- [ ] T024 [US1] Implement the system prompt with verified-observation and hypothesis separation in `backend/app/prompts/system.md` covering FR-008.
- [ ] T025 [P] [US1] Implement the KPI cards and March decline workspace in `frontend/src/components/KpiCards.tsx` and `frontend/src/pages/Workspace.tsx` covering FR-007.
- [ ] T026 [P] [US1] Implement expandable SQL and supporting evidence views in `frontend/src/components/SqlEvidence.tsx` covering FR-009.
- [ ] T027 [P] [US1] Write frontend KPI and evidence rendering tests in `frontend/tests/Workspace.test.tsx` covering FR-007 and FR-009.

**Checkpoint**: User Story 1 is independently functional and demonstrates the March revenue decline.

---

## Phase 4: User Story 2 - Compare KPIs and Break Down Results (Priority: P2)

**Goal**: Support month-over-month comparisons and dimensional evidence for core KPIs.

**Independent Test**: Run supported revenue, profit, cost, margin and orders questions against the seeded dataset
and verify deterministic values and breakdown rendering.

- [ ] T028 [P] [US2] Write comparison tests for profit margin and operating cost in `backend/tests/test_kpi_calculator.py` covering FR-006.
- [ ] T029 [P] [US2] Write regional and category breakdown tests in `backend/tests/test_investigation.py` covering FR-010.
- [ ] T030 [US2] Implement metadata-aware intent and KPI identification in `backend/app/investigation.py` covering FR-002.
- [ ] T031 [US2] Implement regional, product and monthly result formatting for `data-model.md` `Monthly KPI Record.region`, `Monthly KPI Record.product_category`, `Monthly KPI Record.sales_channel` and `Investigation Response.supporting_results` in `backend/app/schemas.py` covering FR-010.
- [ ] T032 [P] [US2] Implement trend and breakdown charts in `frontend/src/components/TrendChart.tsx` and `frontend/src/components/BreakdownTable.tsx` covering FR-010.
- [ ] T033 [P] [US2] Write chart and table rendering tests in `frontend/tests/Breakdown.test.tsx` covering FR-010.

**Checkpoint**: User Story 2 works independently for supported KPI comparisons and breakdowns.

---

## Phase 5: User Story 3 - Separate Evidence from Hypotheses (Priority: P2)

**Goal**: Make verified findings and uncertain explanations visually and structurally distinct.

**Independent Test**: Inspect a complete March response and verify separate verified and hypothesis fields and labels.

- [ ] T034 [P] [US3] Write structured-output tests for verified observations and hypotheses in `backend/tests/test_llm_schemas.py` covering FR-008.
- [ ] T035 [P] [US3] Write evidence-grounding tests that reject missing or invented evidence in `backend/tests/test_investigation.py` covering FR-007 and FR-008.
- [ ] T036 [US3] Implement Pydantic output validation and provider retry-once behavior for `data-model.md` `Investigation Response.executive_summary`, `Investigation Response.verified_observations`, `Investigation Response.hypotheses`, `Investigation Response.supporting_results` and `SQL Validation Result.allowed` in `backend/app/schemas.py` and `backend/app/llm.py` covering FR-003 and FR-008.
- [ ] T037 [US3] Implement verified/hypothesis labels in `frontend/src/components/EvidencePanel.tsx` covering FR-008.
- [ ] T038 [P] [US3] Write frontend labels and insufficient-evidence tests in `frontend/tests/EvidencePanel.test.tsx` covering FR-008 and FR-012.

**Checkpoint**: Verified and hypothetical content is clear and unsupported findings are blocked.

---

## Phase 6: User Story 4 - Fail Safely on Unsupported or Unsafe Requests (Priority: P1)

**Goal**: Provide clear, guarded behavior for unsupported questions and destructive SQL.

**Independent Test**: Run offline provider, database and SQL rejection cases and verify distinct error messages.

- [ ] T039 [P] [US4] Write unsupported-question and missing-data tests in `backend/tests/test_investigation.py` covering FR-012.
- [ ] T040 [P] [US4] Write provider no-key, outage and rate-limit tests in `backend/tests/test_llm.py` covering FR-011.
- [ ] T041 [P] [US4] Write database timeout and unknown-table tests in `backend/tests/test_database.py` covering FR-004 and FR-005.
- [ ] T042 [US4] Implement unsupported-question and insufficient-data responses in `backend/app/investigation.py` covering FR-012.
- [ ] T043 [US4] Implement provider-specific error mapping in `backend/app/providers/github_models.py` covering FR-011.
- [ ] T044 [US4] Implement database timeout, size limit and error mapping in `backend/app/database.py` covering FR-005.
- [ ] T045 [P] [US4] Implement loading, empty and error states in `frontend/src/components/StatusStates.tsx` covering FR-011.
- [ ] T046 [P] [US4] Write frontend status-state tests in `frontend/tests/StatusStates.test.tsx` covering FR-011.

**Checkpoint**: The application fails safely and keeps user intent visible across provider and database errors.

---

## Phase 7: User Story 5 - Approve Follow-Up Investigation (Priority: P3)

**Goal**: Propose follow-up SQL and execute it only after explicit approval.

**Independent Test**: Verify zero execution before approval and exactly one approved, validated execution.

- [ ] T047 [P] [US5] Write follow-up approval enforcement tests in `backend/tests/test_follow_up.py` covering FR-013.
- [ ] T048 [US5] Implement follow-up proposal and approval state for `data-model.md` `Investigation Request.requested_follow_up` and `Investigation Response.suggested_follow_up_questions` in `backend/app/investigation.py` covering FR-013.
- [ ] T049 [P] [US5] Implement follow-up approval controls in `frontend/src/components/FollowUpApproval.tsx` covering FR-013.
- [ ] T050 [P] [US5] Write follow-up UI approval tests in `frontend/tests/FollowUpApproval.test.tsx` covering FR-013.

**Checkpoint**: Follow-up investigation is optional, validated and human-approved.

---

## Phase 8: Operational Guardrails and Deliverables

- [ ] T051 [P] Implement secret guard PreToolUse hook and unit tests in `.github/hooks/scripts/secret_guard.py` and `.github/hooks/tests/test_secret_guard.py` covering FR-014.
- [ ] T052 [P] Implement destructive-command bouncer and unit tests in `.github/hooks/scripts/bouncer.py` and `.github/hooks/tests/test_bouncer.py` covering FR-004.
- [ ] T053 [P] Implement tests-on-stop hook and unit tests in `.github/hooks/scripts/tests_on_stop.py` and `.github/hooks/tests/test_tests_on_stop.py` covering FR-011.
- [ ] T054 [P] Implement read-only SQL guard hook and unit tests in `.github/hooks/scripts/sql_guard.py` and `.github/hooks/tests/test_sql_guard_hook.py` covering FR-004.
- [ ] T055 [P] Configure all four active hook JSON files in `.github/hooks/01-secret-guard.json` through `.github/hooks/04-read-only-sql.json`.
- [ ] T056 Configure insightiq-mysql-readonly MCP Toolbox in `.vscode/mcp.json` covering FR-005.
- [ ] T057 Create the KPI investigation repository Skill in `.github/skills/kpi-investigation/SKILL.md` covering FR-002 through FR-013.
- [ ] T058 [P] Add Copilot instructions and reusable prompts in `.github/copilot-instructions.md` and `.github/prompts/` covering FR-014.
- [ ] T059 [P] Enable custom agent hooks and MCP-friendly settings in `.vscode/settings.json` covering FR-004.
- [ ] T060 Create genuine MCP usage evidence in `evidence/mcp-proof.md` covering FR-005.
- [ ] T061 Create Skill invocation evidence in `evidence/skill-used.md` covering FR-002 through FR-013.
- [ ] T062 Create hook firing evidence in `evidence/hooks-firing.md` covering FR-004 and FR-014.

**Checkpoint**: Development guardrails and course deliverables are active and evidenced.

---

## Phase 9: Polish and Cross-Cutting Concerns

- [ ] T063 [P] Add sidebar sample questions and recent sessions in `frontend/src/components/Sidebar.tsx` covering FR-001.
- [ ] T064 [P] Add accessible loading and empty states across `frontend/src/` covering FR-011.
- [ ] T065 [P] Add backend request logging and redaction tests in `backend/tests/test_logging.py` covering FR-014.
- [ ] T066 [P] Add Docker Compose readiness and health checks in `docker-compose.yml` covering FR-011.
- [ ] T067 [P] Add architecture diagram and setup documentation in `docs/architecture.md` and `README.md` covering FR-001.
- [ ] T068 [P] Add a three-minute demonstration script and submission checklist in `docs/demo-script.md` and `docs/submission-checklist.md`.
- [ ] T069 Run the complete offline backend, frontend and lint gates and fix only failures revealed by tests.
- [ ] T070 Validate the quickstart walkthrough and record result in `evidence/quickstart-validation.md`.

---

## Dependencies & Execution Order

- Phase 1 setup has no dependencies and establishes project manifests.
- Phase 2 foundation blocks every user story.
- User Story 1 is the MVP and should be completed before later stories.
- User Stories 2 and 3 may proceed in parallel after the foundation and primary investigation modules exist.
- User Story 4 depends on foundation and SQL guard behavior.
- User Story 5 depends on successful investigation and SQL guard behavior.
- Polish depends on all desired user stories completing.

## Parallel Opportunities

- T002-T005 can run in parallel after setup starts.
- T008-T013 can run in parallel once test fixtures and settings patterns are established.
- US1 tests T015-T018 can run in parallel; frontend tests T025-T027 can run after API contracts are fixed.
- US2 and US3 story tasks can run in parallel after foundation.
- Hook tasks T051-T055 can run in parallel and SQL/MCP evidence tasks follow working infrastructure.

## Implementation Strategy

### MVP First

1. Complete Phases 1-2.
2. Complete Phase 3, User Story 1.
3. Stop and validate the March decline walkthrough independently.
4. Add each remaining story one at a time.

### Incremental Delivery

1. Foundation ready.
2. Add and verify March decline MVP.
3. Add KPI breakdowns.
4. Add evidence/hypothesis separation.
5. Add failure safety and follow-up approval.
6. Finish guardrails, evidence, CI and demo documentation.
