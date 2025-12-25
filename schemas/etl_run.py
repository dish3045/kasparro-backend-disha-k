from sqlalchemy import Column, Integer, String, DateTime
from sqlalchemy.sql import func
from core.db import Base

class ETLRun(Base):
    __tablename__ = "etl_runs"

    id = Column(Integer, primary_key=True)
    source = Column(String)
    status = Column(String)
    records_processed = Column(Integer)
    started_at = Column(DateTime, server_default=func.now())
    finished_at = Column(DateTime)
    error_message = Column(String, nullable=True)
