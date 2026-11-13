from __future__ import annotations

import os
from celery import Celery
from app.core.config import get_settings


settings = get_settings()

# Celery expects "redis://host:port/db" broker by default; use redis_url from settings
broker_url = os.getenv("CELERY_BROKER_URL", settings.redis_url)
backend_url = os.getenv("CELERY_RESULT_BACKEND", settings.redis_url)

celery_app = Celery(
    "buyflow",
    broker=broker_url,
    backend=backend_url,
    include=["app.core.tasks"],
)

celery_app.conf.task_serializer = "json"
celery_app.conf.result_serializer = "json"
celery_app.conf.accept_content = ["json"]
celery_app.conf.result_expires = 3600
