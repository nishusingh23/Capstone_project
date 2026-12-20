# InsightIQ — Ask Your KPIs

InsightIQ helps business analysts investigate synthetic monthly KPI data with
natural-language questions. It shows deterministic KPI comparisons, SQL,
supporting evidence and clearly labelled hypotheses.

## Run locally

```sh
cp .env.example .env
cd backend
uv sync --extra dev
uv run pytest -q
uv run uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```

In another terminal:

```sh
cd frontend
npm install
npm run dev -- --host 0.0.0.0
```

Docker Compose is available, but the Docker daemon must be running:

```sh
docker compose up --build
```

## Quality gates

- Backend: `cd backend && uv run pytest -q && uv run ruff check . && uv run ruff format --check .`
- Frontend: `cd frontend && npm test -- --run && npm run build`

## Repository evidence

- Spec Kit: `prd.md`, `.specify/memory/constitution.md`, `specs/001-insightiq-kpis/`
- Hook unit evidence: `evidence/hooks-firing.md`
- MCP evidence status: `evidence/mcp-proof.md`
- Skill evidence status: `evidence/skill-used.md`

## Scope

This release uses only synthetic data and excludes authentication, multi-tenancy,
production cloud deployment, predictive ML and autonomous database writes.