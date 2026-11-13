from __future__ import annotations

import asyncio

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.middleware.gzip import GZipMiddleware

from app.api import (
    routes_auth,
    routes_cart,
    routes_catalog,
    routes_history,
    routes_integrations,
    routes_orders,
    routes_payments,
    routes_plans,
    routes_pricing,
    routes_users,
)
from app.core.config import get_settings
from app.core.events import event_bus
from app.services.logging.logger import configure_logging, get_logger

configure_logging()
settings = get_settings()
logger = get_logger(__name__)

app = FastAPI(title=settings.app_name)

app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.cors_origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)
app.add_middleware(GZipMiddleware, minimum_size=1000)


@app.on_event("startup")
async def startup_event() -> None:
    if settings.opentelemetry_endpoint:
        from opentelemetry import trace
        from opentelemetry.exporter.otlp.proto.grpc.trace_exporter import OTLPSpanExporter
        from opentelemetry.sdk.resources import Resource
        from opentelemetry.sdk.trace import TracerProvider
        from opentelemetry.sdk.trace.export import BatchSpanProcessor

        provider = TracerProvider(resource=Resource.create({"service.name": "buyflow-api"}))
        processor = BatchSpanProcessor(OTLPSpanExporter(endpoint=settings.opentelemetry_endpoint))
        provider.add_span_processor(processor)
        trace.set_tracer_provider(provider)


app.include_router(routes_auth.router)
app.include_router(routes_users.router)
app.include_router(routes_catalog.router)
app.include_router(routes_cart.router)
app.include_router(routes_orders.router)
app.include_router(routes_payments.router)
app.include_router(routes_history.router)
app.include_router(routes_plans.router)
app.include_router(routes_integrations.router)
app.include_router(routes_pricing.router)


event_bus.subscribe("order.created", lambda payload: logger.info("order.created", **payload))
event_bus.subscribe("stock.synced", lambda payload: logger.info("stock.synced", **payload))
