# python-boilerplate

FastAPI + PostgreSQL + SQLAlchemy + Alembic boilerplate with split `api`, `batch`, and shared `domain` packages.

## Install

```bash
pip install -r requirements.txt
pip install -r requirements-dev.txt
```

## Environment

```bash
cp .env.example .env
```

```env
DATABASE_URL=postgresql+psycopg://boilerplate:boilerplate@localhost:5432/boilerplate
```

## Run Database

```bash
docker compose up -d
```

## Run Migration

```bash
alembic upgrade head
```

## Run API

```bash
uvicorn api.main:app --reload
```

## Run Batch API

```bash
uvicorn batch.main:app --reload --port 8001
```

## Run Batch CLI

```bash
python -m batch.main sample_batch
```

## Sample APIs

- `GET /api/v1/samples/ping`
- `GET /health`
- `POST /api/v1/items`
- `GET /api/v1/items`
- `GET /api/v1/items/{item_id}`
- `PUT /api/v1/items/{item_id}`
- `DELETE /api/v1/items/{item_id}`
- `POST /api/v1/batches/sample/run`

## Batch APIs

- `GET /health`
- `POST /batch/v1/jobs/sample/run`
