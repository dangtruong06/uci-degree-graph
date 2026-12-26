from sqlalchemy import ForeignKey, Enum
from sqlalchemy.orm import Mapped, mapped_column, relationship
from app.db.base import Base
from app.models.program import Program
from typing import Any
from sqlalchemy.dialects.postgresql import JSONB
from enum import StrEnum

class RequirementType(StrEnum):
    COURSE = "Course"
    GROUP = "Group"
    UNIT = "Unit"
    MARKER = "Marker"

class Requirement(Base):
    __tablename__ = "requirements"

    id: Mapped[int] = mapped_column(primary_key=True)
    program_id: Mapped[int] = mapped_column(ForeignKey(Program.id, ondelete="CASCADE"), index=True)
    parent_id: Mapped[int | None] = mapped_column(ForeignKey("requirements.id", ondelete="CASCADE"), index=True)
    anteater_id: Mapped[str] = mapped_column()
    label: Mapped[str] = mapped_column()
    requirement_type: Mapped[RequirementType] = mapped_column(
        Enum(
            RequirementType,
            native_enum=False,
            create_constraint=True,
            name="requirement_type",
            values_callable=lambda e: [m.value for m in e])
            )
    required_count: Mapped[int | None] = mapped_column()
    position: Mapped[int] = mapped_column()
    qualifiers: Mapped[list[dict[str, Any]] | None] = mapped_column(
        JSONB(none_as_null=True)
    )
    parent: Mapped["Requirement | None"] = relationship(
        back_populates="children", remote_side=[id]
    )

    children: Mapped[list["Requirement"]] = relationship(
        back_populates="parent",
        order_by="Requirement.position",
        cascade="all, delete-orphan",
        passive_deletes=True
    )

    courses: Mapped[list["RequirementCourse"]] = relationship(
        back_populates="requirement",
        cascade="all, delete-orphan",
        passive_deletes=True
    )

class RequirementCourse(Base):
    __tablename__ = "requirement_courses"

    requirement_id: Mapped[int] = mapped_column(ForeignKey("requirements.id", ondelete="CASCADE"), primary_key=True)
    course_id: Mapped[str] = mapped_column(ForeignKey("courses.id"), primary_key=True, index=True)
    constraints: Mapped[dict[str, Any] | None] = mapped_column(
        JSONB(none_as_null=True)
    )
    requirement: Mapped["Requirement"] = relationship(
        back_populates="courses"
    )

