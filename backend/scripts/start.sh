#!/bin/sh
# Arranque de la demo: crea la base SQLite con datos de ejemplo y levanta la API
set -e
cd /app
export PYTHONPATH=/app
if [ ! -f buyflow.db ]; then
  python scripts/seed.py
fi
exec uvicorn app.main:app --host 0.0.0.0 --port ${PORT:-8000}
