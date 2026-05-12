from __future__ import annotations

from collections.abc import Iterable

from fastapi import FastAPI
from opentelemetry import trace
from opentelemetry.exporter.otlp.proto.grpc.trace_exporter import OTLPSpanExporter
from opentelemetry.instrumentation.fastapi import FastAPIInstrumentor
from opentelemetry.instrumentation.logging import LoggingInstrumentor
from opentelemetry.sdk.resources import Resource
from opentelemetry.sdk.trace import TracerProvider
from opentelemetry.sdk.trace.export import BatchSpanProcessor

_logging_instrumented = False
_tracing_initialized = False


def configure_tracing(
    service_name: str,
    environment: str,
    endpoint: str,
    enabled: bool,
) -> None:
    global _logging_instrumented
    global _tracing_initialized

    if not _logging_instrumented:
        LoggingInstrumentor().instrument(set_logging_format=False)
        _logging_instrumented = True

    if not enabled or _tracing_initialized:
        return

    resource = Resource.create(
        {
            "service.name": service_name,
            "deployment.environment": environment,
        }
    )
    provider = TracerProvider(resource=resource)
    provider.add_span_processor(
        BatchSpanProcessor(
            OTLPSpanExporter(endpoint=endpoint, insecure=True),
        )
    )
    trace.set_tracer_provider(provider)
    _tracing_initialized = True


def instrument_fastapi(app: FastAPI, excluded_urls: Iterable[str] | None = None) -> None:
    excluded = ",".join(excluded_urls or [])
    FastAPIInstrumentor.instrument_app(app, excluded_urls=excluded)
