# InsightIQ — Ask Your KPIs Constitution

## Core Principles

### I. Evidence Before Explanation
Every KPI answer MUST distinguish verified observations from hypotheses. Numeric conclusions MUST come from
deterministic calculations and actual query results, never from model-generated values. Unsupported answers
MUST state the data limitation and MUST NOT invent findings.

### II. Read-Only Database Safety
All database access MUST use approved metadata and a dedicated SELECT-only account. Generated SQL MUST pass
MySQL dialect parsing, statement and side-effect rejection, table/column allowlists, result limits and timeout
controls before execution. Write, DDL and multi-statement SQL MUST remain prohibited.

### III. Protocol-Based Modularity
The application MUST keep the LLM behind `LLMClient`, database access behind an injectable repository or
database protocol, and router code thin. The stack MUST remain FastAPI, Pydantic, SQLAlchemy, SQLGlot,
React/TypeScript/Vite and MySQL 8 unless `prd.md` is formally amended.

### IV. Test-First and Offline Verification
Every functional requirement MUST map to an automated test, and implementation MUST follow test-first
development. Tests MUST use fake LLM and database implementations and MUST make no live model or external
service calls. A failing test or lint gate blocks the next implementation task.

### V. Secrets and Privacy
Credentials and API keys MUST exist only in environment variables, such as `.env`, and MUST never reach
source, logs or the frontend. Synthetic data only MUST be used, and user text, request bodies and personal
data MUST not be logged or persisted.

### VI. Scope Discipline
The repository MUST implement only release requirements in `prd.md`. Authentication, multi-tenancy,
production deployment, predictive ML, autonomous writes and real enterprise integrations are deferred unless
the PRD is changed explicitly. Complexity MUST be justified by a linked requirement and test.

## Security and Technology Constraints
The runtime MUST use a separate MySQL provisioning account only during initialization and an application
account restricted to the approved database and SELECT operations. MCP Toolbox development credentials MUST
follow the same least-privilege principle. The system prompt MUST remain in
`backend/app/prompts/system.md`, and provider SDK calls MUST remain behind `LLMClient`.

## Development Workflow and Quality Gates
Implementation proceeds through the Spec Kit phases: constitution, specification, plan, tasks, analysis and
implement. A task MUST identify its functional requirement and test file, with tests run before the task is
marked complete. Pytest, Ruff, Vitest, frontend build validation and GitHub Actions MUST pass before the
stage or task is complete. Hook, MCP and Skill evidence MUST be genuine and stored under `evidence/`.

## Governance
This constitution governs repository practices and is subordinate to `prd.md` when both documents conflict;
any conflict MUST be resolved by amending `prd.md` explicitly. Amendments require a documented rationale,
version increment and compatibility review. PRs and implementation reviews MUST verify compliance with all
principles. `prd.md` wins when it conflicts with this constitution until both documents are reconciled.

**Version**: 1.0.0 | **Ratified**: 2026-12-20 | **Last Amended**: 2026-12-20
