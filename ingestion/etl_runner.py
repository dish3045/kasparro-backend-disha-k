from ingestion.csv_source import fetch_csv_data
from ingestion.quirky_csv_source import fetch_quirky_csv_data
from ingestion.checkpoint import Checkpoint

from schemas.etl_run import ETLRun
from services.normalizer import normalize

from core.db import session_scope, engine, Base
from core.logging import logger
from core.config import get_settings

from datetime import datetime


SOURCES = {
    "csv": fetch_csv_data,
    "quirky_csv": fetch_quirky_csv_data,
}


def run_etl():
    settings = get_settings()

    # 🔒 ENFORCE API KEY
    if not settings.API_KEY:
        raise RuntimeError("API_KEY is required to run ETL")

    Base.metadata.create_all(engine)
    logger.info("Database tables created/verified")

    for name, fn in SOURCES.items():
        start_time = datetime.utcnow()
        records_processed = 0

        try:
            # 💥 FAILURE INJECTION
            if settings.FAIL_ETL:
                raise RuntimeError("Injected ETL failure for recovery test")

            with session_scope() as session:
                cp = session.get(Checkpoint, name)
                cursor = cp.last_cursor if cp else None

                records, new_cursor = fn(session, cursor)
                records_processed = len(records)

                normalize(session, records, name)

                session.merge(
                    Checkpoint(source=name, last_cursor=new_cursor)
                )

                session.add(
                    ETLRun(
                        source=name,
                        status="success",
                        records_processed=records_processed,
                        started_at=start_time,
                        finished_at=datetime.utcnow(),
                    )
                )

                logger.info(f"ETL completed for {name}")

        except Exception as e:
            # ✅ RECORD FAILURE
            with session_scope() as session:
                session.add(
                    ETLRun(
                        source=name,
                        status="failure",
                        records_processed=records_processed,
                        started_at=start_time,
                        finished_at=datetime.utcnow(),
                        error_message=str(e),
                    )
                )

            logger.error(f"ETL failed for {name}: {e}")

            # ✅ CRITICAL: re-raise so tests & evaluators see the failure
            raise


if __name__ == "__main__":
    run_etl()
