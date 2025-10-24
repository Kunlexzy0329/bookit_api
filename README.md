# BookIt API

Production-ready FastAPI scaffold for BookIt (FastAPI + PostgreSQL + SQLAlchemy + Alembic).

## Quickstart (local)
1. Copy `.env.example` to `.env` and update values.
2. Start DB: `docker-compose up -d` or use local Postgres.
3. Install deps: `pip install -r requirements.txt`
4. Run migrations: `alembic upgrade head`
5. Start server: `uvicorn app.main:app --reload --host 0.0.0.0 --port 8000`

Docs: `/docs` (Swagger), `/redoc`.
