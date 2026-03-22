from datetime import datetime

from sqlalchemy import DateTime, JSON, String
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.models.base import Base, TimestampMixin, UUIDMixin


class ClientIdentity(UUIDMixin, TimestampMixin, Base):
    __tablename__ = "client_identities"

    full_name: Mapped[str] = mapped_column(String(255), index=True)
    email: Mapped[str | None] = mapped_column(String(255), nullable=True, index=True)
    phone: Mapped[str | None] = mapped_column(String(50), nullable=True)
    birth_date: Mapped[datetime | None] = mapped_column(DateTime(timezone=True), nullable=True)
    extra_fields: Mapped[dict] = mapped_column(JSON, default=dict)

    submissions = relationship("ClientSubmission", back_populates="client_identity")
