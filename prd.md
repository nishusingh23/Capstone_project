# InsightIQ — Ask Your KPIs — PRD

## 1. One paragraph
InsightIQ helps a business analyst or manager investigate monthly KPI performance. They enter a natural-language question, the app retrieves approved MySQL metadata, generates and safely validates SQL, executes a read-only query, and combines deterministic KPI calculations with evidence-backed findings and clearly labelled hypotheses. It is complete when a user can ask “Why did revenue drop in March?”, see the February-to-March comparison and regional contribution with supporting SQL/results, and complete the walkthrough in three minutes.

## 2. User
Business analysts and managers investigating revenue, profit, costs, orders or margins. They understand business terms but not SQL, and may need evidence before drawing conclusions.

## 3. Happy path (three-minute demo)
1. Open InsightIQ and choose “Why did revenue drop in March?”.
2. The app identifies the KPI/dimensions and shows generation/loading state.
3. It validates and executes read-only SQL against synthetic MySQL KPI data.
4. It presents the February and March values, absolute/percentage change, regional contribution, generated SQL and supporting rows.
5. It separates verified observations from labelled hypotheses and offers follow-up questions.

## 4. Out of scope for release
- Authentication, multi-tenancy, roles, production cloud deployment and audit history.
- Real enterprise integrations or confidential data.
- Predictive machine learning and autonomous database writes.
- Unrestricted SQL, stored procedures or multiple statements.
- Editing synthetic data after setup except through the provisioning account.

## 5. Architecture and layout
- Backend: Python 3.12, FastAPI, Pydantic, SQLAlchemy, SQLGlot and pytest in `backend/`.
- Frontend: React, TypeScript and Vite in `frontend/`.
- Storage: MySQL 8 via a dedicated `insightiq_ro` SELECT-only account; synthetic monthly KPI data only.
- Model: GitHub Models behind an `LLMClient` protocol with one provider implementation and fake offline clients.
- Database access: approved metadata and SQL validation stay in backend services; runtime execution may use SQLAlchemy.
- Development MCP: MySQL MCP server named `insightiq-mysql-readonly`, using MCP Toolbox with read-only credentials.

## 6. Functional requirements
FR-1: Chat with natural-language business questions and sample questions.
FR-2: Identify intent, KPI and relevant dimensions from approved metadata.
FR-3: Generate Pydantic-validated, MySQL-compatible diagnostic SQL.
FR-4: Reject unsafe SQL using SQLGlot, statement/table/column allowlists and read-only execution controls.
FR-5: Execute approved read-only queries with timeout and result limits.
FR-6: Calculate current, comparison, absolute and percentage KPI changes deterministically, including division-by-zero handling.
FR-7: Explain verified results and label hypotheses separately.
FR-8: Show generated SQL, supporting rows and relevant charts/tables.
FR-9: Handle unsupported questions, insufficient data, invalid SQL, provider failures, no credentials, rate limits and database errors without inventing findings.
FR-10: If implemented, require explicit approval before executing proposed follow-up SQL.

## 7. API and UX
- `GET /api/health` → service, model and configuration status.
- `POST /api/investigate` → `{question, session_id?}` → structured investigation response.
- Error envelope: `{"error":{"code","message","request_id"}}`; codes include `VALIDATION_ERROR`, `SQL_REJECTED`, `DATA_UNAVAILABLE`, `LLM_NOT_CONFIGURED`, `RATE_LIMITED`, `LLM_PROVIDER_ERROR` and `DATABASE_ERROR`.
- Frontend states: loading, empty, unsupported, SQL rejected, database failure, provider failure and success.

## 8. Data and operations
- Synthetic monthly rows cover 24+ months, month, region, category, channel and all required measures.
- Deterministic March-vs-February decline and regional contribution must be documented and testable.
- Data dictionary defines units, aggregation rules and business meaning.
- Local-only development, no retention policy and no audit history in release v1.
- Secrets come from `.env`; `insightiq_ro` is provisioned separately and has no DDL/write permissions.
- No personal data, credentials or request bodies are stored or logged.

## 9. The model
- Provider: GitHub Models initially; implementation is replaceable behind `LLMClient`.
- System prompt: `backend/app/prompts/system.md`.
- Structured Pydantic output; retry once on invalid output, then fail clearly.
- Maximum tokens and configurable per-session request limits from environment settings.
- A provider-free mode starts successfully and returns `LLM_NOT_CONFIGURED` for investigations.

## 10. Quality gates and dependencies
- Pytest and offline fake LLM/database tests; Ruff for Python; Vitest for frontend.
- GitHub Actions runs backend tests/lint and frontend build/tests.
- Docker Compose starts MySQL and the application services.
- SQL generation and all database tests must never require a live provider.
- MCP Toolbox configuration and installed version will be verified before implementation.

## 11. Acceptance walkthrough
1. A stranger starts the app from the README with Docker Compose.
2. The app loads synthetic KPI data and the March decline appears in the sidebar or welcome state.
3. Asking “Why did revenue drop in March?” returns verified February/March values and regional contribution.
4. Generated SQL is visible and all supporting evidence matches actual query results.
5. Verified observations and hypotheses are visibly separate; unsupported answers are not invented.
6. Missing key, provider outage and database failure each show a specific error while retaining the question.
7. Automated tests cover calculations, SQL guardrails, fake providers/databases and frontend states.

## 12. Later
- Follow-up query approval, if included after core acceptance passes.
- Session persistence, authentication, multi-tenancy and production deployment.
- Scheduled reports, streaming responses and real enterprise integrations.
