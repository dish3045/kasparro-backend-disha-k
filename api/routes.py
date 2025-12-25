from fastapi import APIRouter, Depends
from core.security import verify_api_key
from core.db import session_scope
from schemas.unified import UnifiedRecord
from services.stats import get_stats
import uuid
import time
from sqlalchemy import text


router = APIRouter(dependencies=[Depends(verify_api_key)])


@router.get("/data")
def get_data(page: int = 1, size: int = 10):
    start = time.time()

    with session_scope() as s:
        rows = (
            s.query(UnifiedRecord)
            .offset((page - 1) * size)
            .limit(size)
            .all()
        )

        data = [
            {
                "record_id": r.record_id,
                "name": r.name,
                "value": r.value,
                "source": r.source,
            }
            for r in rows
        ]

    return {
        "request_id": str(uuid.uuid4()),
        "api_latency_ms": int((time.time() - start) * 1000),
        "data": data,
    }


@router.get("/stats")
def stats():
    """
    P1 stats endpoint:
    - Total records
    - Number of sources
    - Last ETL run metadata
    """
    with session_scope() as s:
        return get_stats(s)


@router.get("/health")
def health():
    with session_scope() as s:
        s.execute(text("SELECT 1"))
    return {"status": "ok"}
