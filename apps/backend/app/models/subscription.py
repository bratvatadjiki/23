from datetime import datetime

from sqlalchemy import DateTime, Enum, ForeignKey, String
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.models.base import Base, TimestampMixin, UUIDMixin
from app.models.enums import AccessStatus


class Subscription(UUIDMixin, TimestampMixin, Base):
    __tablename__ = "subscriptions"

    psychologist_id: Mapped[str] = mapped_column(ForeignKey("users.id", ondelete="CASCADE"), index=True)
    status: Mapped[AccessStatus] = mapped_column(Enum(AccessStatus), default=AccessStatus.ACTIVE)
    access_until: Mapped[datetime] = mapped_column(DateTime(timezone=True), index=True)
    plan_name: Mapped[str] = mapped_column(String(100), default="manual")
    notes: Mapped[str | None] = mapped_column(String(255), nullable=True)

    psychologist = relationship("User", back_populates="subscriptions")
