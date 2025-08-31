from sqlalchemy import ForeignKey
from sqlalchemy.orm import Mapped, mapped_column, relationship
from src.core.orm.base import Base, str_255, str_255_unique


class User(Base):
    __tablename__ = "users"

    email: Mapped[str_255_unique]
    first_name: Mapped[str_255]
    last_name: Mapped[str_255]
    role_id: Mapped[int] = mapped_column(ForeignKey("roles.id"), nullable=False)
    role: Mapped["Role"] = relationship("Role", back_populates="users")
