# Quickstart Validation: InsightIQ

## Prerequisites

- Docker Desktop or Docker Engine with the daemon available
- Docker Compose
- Git, Python 3.12 and Node.js
- Environment settings copied from `.env.example`
- A synthetic MySQL database initialized only through the approved provisioning account

## Start the application

```sh
docker compose up --build
```

Open the frontend URL documented by Docker Compose, normally on the local development host.

## Validate the primary journey

1. Open the March revenue decline sample question.
2. Submit the question and wait for the evidence response.
3. Confirm the February and March values, absolute change and percentage change match the data dictionary.
4. Confirm the regional breakdown identifies the expected declining region.
5. Expand the SQL viewer and compare the SQL and supporting rows with the result.
6. Verify the response shows verified observations separately from hypotheses.

## Validate safe failures

1. Start without a model key and submit a question.
2. Confirm the no-key message appears and the question remains in the chat.
3. Submit an unsupported question and confirm a limitation is shown.
4. Run SQL guard tests that include write, DDL, procedure and multiple-statement examples.
5. Confirm none of these examples execute against the database.

## Validation commands

```sh
cd backend && python -m pytest -q && ruff check . && ruff format --check .
cd ../frontend && npm test -- --run && npm run build
docker compose config
```

Expected result: all offline tests and builds pass, the primary March scenario matches the documented expected
values, and no live model or external service is called by the test suite.
