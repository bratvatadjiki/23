from sqlalchemy import ForeignKey, Integer, String, Text
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.models.base import Base, SoftDeleteMixin, TimestampMixin, UUIDMixin


class TestSection(UUIDMixin, TimestampMixin, SoftDeleteMixin, Base):
    __tablename__ = "test_sections"

    test_id: Mapped[str] = mapped_column(ForeignKey("tests.id", ondelete="CASCADE"), index=True)
    title: Mapped[str] = mapped_column(String(255))
    description: Mapped[str] = mapped_column(Text, default="")
    order_index: Mapped[int] = mapped_column(Integer, default=0)

    test = relationship("Test", back_populates="sections")
    questions = relationship("Question", back_populates="section", cascade="all, delete-orphan")
