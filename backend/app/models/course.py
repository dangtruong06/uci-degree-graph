from sqlalchemy.orm import Mapped, mapped_column
from sqlalchemy import Numeric
from typing import Any
from sqlalchemy.dialects.postgresql import JSONB
from app.db.base import Base

class Course(Base):
    __tablename__ = "courses"

    id: Mapped[str] = mapped_column(primary_key=True)
    title: Mapped[str] = mapped_column()
    course_number: Mapped[str] = mapped_column()
    department: Mapped[str] = mapped_column(index=True)
    min_units: Mapped[float] = mapped_column(Numeric(4, 1, asdecimal=False))
    max_units: Mapped[float] = mapped_column(Numeric(4, 1, asdecimal=False))
    prerequisite_tree: Mapped[dict[str, Any] | None] = mapped_column(JSONB(none_as_null=True))
    description: Mapped[str | None] = mapped_column()