from sqlalchemy import ForeignKey, UniqueConstraint, String
from sqlalchemy.orm import Mapped, mapped_column
from app.db.base import Base

class Program(Base):
    __tablename__ = "programs"
    __table_args__ = (UniqueConstraint("code", "catalog_year"),)

    id: Mapped[int] = mapped_column(primary_key=True)
    name: Mapped[str] = mapped_column()
    code: Mapped[str] = mapped_column()
    catalog_year: Mapped[str] = mapped_column(String(8))
    parent_program_id: Mapped[int | None] = mapped_column(ForeignKey('programs.id', ondelete="CASCADE"))
