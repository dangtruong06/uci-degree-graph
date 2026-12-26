# logs ingestion run history 

from sqlalchemy import DateTime, String, Enum, Text, func
from sqlalchemy.orm import Mapped, mapped_column
from app.db.base import Base
from enum import StrEnum
from datetime import datetime

class IngestionStatus(StrEnum):
    RUNNING = "running"
    SUCCEEDED = "succeeded"
    FAILED = "failed"

class IngestionRun(Base):
    __tablename__ = "ingestion_runs"

    id: Mapped[int] = mapped_column(primary_key=True)
    catalog_year: Mapped[str] = mapped_column(String(8))
    status: Mapped[IngestionStatus] = mapped_column(Enum(
                IngestionStatus,
                native_enum=False,
                create_constraint=True,
                name="status",
                values_callable=lambda e: [m.value for m in e])
                )
    started_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), server_default=func.now())
    finished_at: Mapped[datetime | None] = mapped_column(DateTime(timezone=True),)
    programs_count: Mapped[int] = mapped_column(server_default="0")
    courses_count: Mapped[int] = mapped_column(server_default="0")
    error_message: Mapped[str | None] = mapped_column(Text())