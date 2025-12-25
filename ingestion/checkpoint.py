from sqlalchemy import Column, String, DateTime
from sqlalchemy.sql import func
from core.db import Base

class Checkpoint(Base):
    __tablename__ = "etl_checkpoints"
    source = Column(String, primary_key=True)
    last_cursor = Column(String)
    updated_at = Column(DateTime, server_default=func.now(), onupdate=func.now())
