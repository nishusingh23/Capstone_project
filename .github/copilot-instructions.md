# InsightIQ Copilot Instructions

- Stack: Python 3.12/FastAPI/Pydantic/SQLAlchemy/SQLGlot/MySQL 8 and React/TypeScript/Vite.
- Keep provider SDK calls behind `LLMClient` in `backend/app/llm.py`.
- Keep database access behind injected implementations and never execute unvalidated SQL.
- Follow `prd.md` and the Spec Kit artifacts; never add out-of-scope features.
- Write tests first and mock the model/database in every offline test.
- Never log request bodies, secrets, API keys or personal data.
- Run `cd backend && uv run pytest -q && uv run ruff check . && uv run ruff format --check .`.
- Run `cd frontend && npm test -- --run && npm run build`.
