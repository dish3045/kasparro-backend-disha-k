from sqlalchemy import Column, String, Integer, DateTime
from core.db import Base

class UnifiedRecord(Base):
    __tablename__ = "unified_records"
    record_id = Column(String, primary_key=True)
    name = Column(String)
    value = Column(Integer)
    source = Column(String)
    created_at = Column(DateTime)
