# Implementation Plan: InsightIQ — Ask Your KPIs

**Branch**: `001-insightiq-kpis` | **Date**: 2026-12-20 | **Spec**: [spec.md](./spec.md)

## Summary

InsightIQ provides evidence-backed natural-language KPI investigations over synthetic MySQL monthly data.
The backend translates approved business questions into metadata-constrained diagnostic SQL, validates SQL
before execution, computes KPI changes in deterministic code, and returns structured verified observations
and hypotheses. A React workspace presents KPI cards, trends, breakdown evidence and safe failure states.

## Technical Context

**Language/Version**: Python 3.12; TypeScript

**Primary Dependencies**: FastAPI, Pydantic, SQLAlchemy, SQLGlot, GitHub Models SDK interface, React, Vite,
Vitest

**Storage**: MySQL 8 with a synthetic monthly KPI table and approved metadata dictionary

**Testing**: Pytest, pytest-asyncio/httpx as needed, fake LLM/database implementations, Ruff, Vitest

**Target Platform**: Docker Compose on macOS/Linux development hosts; browser frontend

**Project Type**: Full-stack web application with a thin backend API and modular frontend

**Performance Goals**: The primary demo completes in under three minutes; investigation API should return a
clear loading state immediately and standard database queries should complete within a configurable timeout

**Constraints**: Read-only SQL, max result size, per-session LLM request limit, no live model calls in tests,
no credentials in logs or source

**Scale/Scope**: Local demo, one anonymous user, 24+ monthly periods and a small set of dimensions/measures

## Constitution Check

*GATE: Passed before Phase 0; rechecked after Phase 1 design.*

- Evidence: KPI values and comparisons will come from deterministic query calculations.
- SQL safety: dedicated read-only account, SQLGlot parsing and allowlists enforce non-negotiable guards.
- Modularity: LLM, database and provider integration boundaries remain behind protocols.
- Test-first: every implementation task identifies a requirement and test file.
- Privacy: synthetic data only; credentials from environment settings and never logged.
- Scope: no authentication, multi-tenancy or production deployment in v1.

## Project Structure

### Documentation (this feature)

```text
specs/001-insightiq-kpis/
├── plan.md
├── research.md
├── data-model.md
├── quickstart.md
├── contracts/
└── spec.md
```

### Source Code (repository root)

```text
backend/
├── app/
│   ├── config.py
│   ├── logging.py
│   ├── errors.py
│   ├── schemas.py
│   ├── llm.py
│   ├── providers/
│   ├── database.py
│   ├── metadata.py
│   ├── sql_guard.py
│   ├── kpi_calculator.py
│   ├── investigation.py
│   ├── prompts/system.md
│   └── routers/
├── tests/
├── pyproject.toml
└── Dockerfile

frontend/
├── src/
│   ├── components/
│   ├── hooks/
│   ├── pages/
│   └── api/
├── tests/
├── package.json
└── Dockerfile

.github/
├── hooks/
├── skills/kpi-investigation/
├── prompts/
└── workflows/ci.yml

.vscode/
├── mcp.json
└── settings.json

docker-compose.yml
.env.example
data/
evidence/
docs/
```

**Structure Decision**: A modular full-stack application with thin FastAPI routers and independently testable
investigation, SQL guard, KPI calculation and LLM provider modules. React remains a separate Vite package.

## Complexity Tracking

No constitution violations are planned. The read-only database and MCP integration are explicit PRD requirements,
not optional complexity.
