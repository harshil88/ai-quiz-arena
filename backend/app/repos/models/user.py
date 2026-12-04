from sqlalchemy import CheckConstraint, Identity, Index, Integer, String, func, text
from sqlalchemy.orm import Mapped, mapped_column

from app.repos.db import Base


class User(Base):
    __tablename__ = "user"

    id: Mapped[int] = mapped_column(Integer, Identity(always=True), primary_key=True)
    game_tag: Mapped[str] = mapped_column(String(30), nullable=False)
    is_host: Mapped[int] = mapped_column(Integer, nullable=False, server_default=text("0"))

    __table_args__ = (
        Index("user_game_tag_lower_key", func.lower(game_tag), unique=True),
        CheckConstraint("is_host IN (0, 1)", name="user_is_host_check"),
    )
