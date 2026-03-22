from sqlalchemy import ForeignKey, Text
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.models.base import Base, TimestampMixin, UUIDMixin


class PsychologistProfile(UUIDMixin, TimestampMixin, Base):
    __tablename__ = "psychologist_profiles"

    user_id: Mapped[str] = mapped_column(ForeignKey("users.id", ondelete="CASCADE"), unique=True)
    avatar_url: Mapped[str | None] = mapped_column(Text, nullable=True)
    bio_markdown: Mapped[str] = mapped_column(Text, default="")
    bio_html: Mapped[str] = mapped_column(Text, default="")
    public_slug: Mapped[str] = mapped_column(Text, unique=True, index=True)

    user = relationship("User", back_populates="psychologist_profile")
