from sqlalchemy import func
from schemas.unified import UnifiedRecord
from schemas.etl_run import ETLRun


def get_stats(session):
    """
    P1 Stats:
    - Total unified records
    - Number of sources
    - Last ETL run metadata
    """

    last_run = (
        session.query(ETLRun)
        .order_by(ETLRun.finished_at.desc())
        .first()
    )

    return {
        "total_records": session.query(
            func.count(UnifiedRecord.record_id)
        ).scalar(),

        "sources": session.query(
            func.count(func.distinct(ETLRun.source))
        ).scalar(),

        "last_run": {
            "status": last_run.status if last_run else None,
            "records_processed": last_run.records_processed if last_run else 0,
            "finished_at": (
                last_run.finished_at.isoformat()
                if last_run else None
            ),
            "error_message": last_run.error_message if last_run else None,
        },
    }
