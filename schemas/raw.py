from sqlalchemy import Column, String, JSON, DateTime
from sqlalchemy.sql import func
from core.db import Base

class RawRecord(Base):
    __tablename__ = "raw_records"
    id = Column(String, primary_key=True)
    payload = Column(JSON)
    source = Column(String)
    ingested_at = Column(DateTime, server_default=func.now())
