import logging
import os
import sys

log = logging.getLogger("display")


def setup_logging():
    logging.basicConfig(level=logging.INFO, stream=sys.stdout,
                        format="%(asctime)s %(levelname)s %(name)s: %(message)s")

    if os.environ.get("ENV") == "pi":
        try:
            from opentelemetry.sdk.logs import LoggerProvider
            from opentelemetry.sdk.logs.export import BatchLogRecordProcessor
            from opentelemetry.sdk.resources import Resource
            from opentelemetry.exporter.otlp.proto.http.log_exporter import OTLPLogExporter
            from opentelemetry.instrumentation.logging.handler import LoggingHandler

            provider = LoggerProvider(resource=Resource.create({"service.name": "display"}))
            provider.add_log_record_processor(BatchLogRecordProcessor(OTLPLogExporter(timeout=5)))
            logging.getLogger().addHandler(LoggingHandler(logger_provider=provider))
        except Exception:
            log.exception("OpenTelemetry setup failed; console logging only")

    sys.excepthook = lambda *exc: log.critical("Display crashed", exc_info=exc)
