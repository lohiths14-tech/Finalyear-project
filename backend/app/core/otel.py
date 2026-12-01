"""
OpenTelemetry Instrumentation - Distributed tracing and observability.

This module provides:
- Tracer setup with Jaeger and console exporters
- FastAPI instrumentation
- Request tracing with correlation IDs
"""

from typing import Optional
import logging

logger = logging.getLogger(__name__)


def setup_otel(
    app=None,
    service_name: str = "agripulse-backend",
    endpoint: str = "localhost:4317",
    traces_exporter: str = "console",
) -> Optional[object]:
    """
    Set up OpenTelemetry instrumentation.
    
    Args:
        app: FastAPI app instance (optional, for auto-instrumentation)
        service_name: Service name for tracing
        endpoint: OTLP endpoint (host:port)
        traces_exporter: Exporter type ("console", "jaeger", "otlp")
        
    Returns:
        Tracer instance or None if dependencies not available
    """
    try:
        from opentelemetry import trace
        from opentelemetry.sdk.trace import TracerProvider
        from opentelemetry.sdk.trace.export import (
            ConsoleSpanExporter,
            SimpleSpanProcessor,
        )
        
        # Set up tracer provider
        trace.set_tracer_provider(TracerProvider())
        
        # Add console exporter for development
        trace.get_tracer_provider().add_span_processor(
            SimpleSpanProcessor(ConsoleSpanExporter())
        )
        
        if traces_exporter == "jaeger":
            from opentelemetry.exporter.jaeger.thrift import JaegerExporter
            trace.get_tracer_provider().add_span_processor(
                SimpleSpanProcessor(JaegerExporter(agent_host_name=endpoint.split(':')[0], agent_port=int(endpoint.split(':')[1])))
            )
        
        if app:
            try:
                from opentelemetry.instrumentation.fastapi import FastAPIInstrumentor
                FastAPIInstrumentor.instrument_app(app)
                logger.info(f"OpenTelemetry FastAPI instrumentation enabled for {service_name}")
            except ImportError:
                logger.warning("opentelemetry-instrumentation-fastapi not installed")
        
        return trace.get_tracer(service_name)
        
    except ImportError as e:
        logger.warning(f"OpenTelemetry not available: {e}")
        return None


def get_tracer(service_name: str = "agripulse-backend"):
    """Get tracer instance."""
    try:
        from opentelemetry import trace
        return trace.get_tracer(service_name)
    except ImportError:
        import logging
        logging.getLogger(__name__).warning("OpenTelemetry not available")
        return None


def with_tracing(operation_name: str, attributes: Optional[dict] = None):
    """Decorator for tracing operations."""
    def decorator(func):
        import functools
        
        @functools.wraps(func)
        async def wrapper(*args, **kwargs):
            tracer = get_tracer()
            if tracer:
                with tracer.start_as_current_span(operation_name) as span:
                    if attributes:
                        for key, value in attributes.items():
                            span.set_attribute(key, value)
                    return await func(*args, **kwargs)
            return await func(*args, **kwargs)
        
        return wrapper
    return decorator