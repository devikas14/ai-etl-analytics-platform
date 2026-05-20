from sqlalchemy import Column, Integer, String, DateTime
from datetime import datetime

from app.database import Base

class PipelineRun(Base):
    __tablename__ = "pipeline_runs"

    id = Column(Integer, primary_key=True, index=True)
    filename = Column(String)
    status = Column(String)
    total_rows = Column(Integer)
    cleaned_rows = Column(Integer)
    schema_info = Column(String)
    created_at = Column(DateTime, default=datetime.utcnow)

    