from sqlalchemy.orm import Mapped, mapped_column
from app.db.base import Base

class Requirement(Base):
    __tablename__ = "requirements"