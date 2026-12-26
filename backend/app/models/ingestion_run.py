from sqlalchemy.orm import Mapped, mapped_column
from app.db.base import Base

class IngestionRun(Base):
    __tablename__ = "ingestion_run"