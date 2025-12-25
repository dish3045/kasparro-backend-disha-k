from schemas.raw import RawRecord
from schemas.unified import UnifiedRecord
from core.logging import logger

EXPECTED_FIELDS = {"id", "name", "value"}

def normalize(session, records, source):
    for r in records:
        drift = EXPECTED_FIELDS - set(r.keys())
        if drift:
            logger.warning(f"Schema drift detected: {drift}")

        session.merge(RawRecord(
            id=str(r.get("id")),
            payload=r,
            source=source
        ))

        session.merge(UnifiedRecord(
            record_id=str(r.get("id")),
            name=r.get("name"),
            value=int(r.get("value", 0)),
            source=source
        ))
