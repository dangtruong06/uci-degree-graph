from sqlalchemy.orm import Mapped, mapped_column
from app.db.base import Base

class Program(Base):
    __tablename__ = "programs"