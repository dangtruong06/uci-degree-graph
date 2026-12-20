from sqlalchemy.orm import Mapped, mapped_column
from app.db.base import Base

class Course(Base):
    __tablename__ = "courses"

    id: Mapped[str] = mapped_column(primary_key=True)