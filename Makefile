.PHONY: dev api tests lint seed openapi

dev:
docker compose up --build

api:
uvicorn app.main:app --reload --app-dir backend

seed:
PYTHONPATH=backend python -m app.scripts.seed

lint:
black --check backend/app backend/tests
isort --check-only backend/app backend/tests
bandit -r backend/app

format:
black backend/app backend/tests
isort backend/app backend/tests

tests:
PYTHONPATH=backend pytest -q backend/tests

openapi:
PYTHONPATH=backend python backend/scripts/generate_openapi.py
