from datetime import datetime

from sqlalchemy import DateTime, Enum, ForeignKey, Integer, JSON
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.models.base import Base, TimestampMixin, UUIDMixin
from app.models.enums import SubmissionStatus


class ClientSubmission(UUIDMixin, TimestampMixin, Base):
    __tablename__ = "client_submissions"

    test_id: Mapped[str] = mapped_column(ForeignKey("tests.id", ondelete="CASCADE"), index=True)
    link_id: Mapped[str] = mapped_column(ForeignKey("distribution_links.id", ondelete="CASCADE"), index=True)
    client_identity_id: Mapped[str] = mapped_column(ForeignKey("client_identities.id", ondelete="CASCADE"), index=True)
    started_at: Mapped[datetime] = mapped_column(DateTime(timezone=True))
    submitted_at: Mapped[datetime | None] = mapped_column(DateTime(timezone=True), nullable=True)
    progress_percent: Mapped[int] = mapped_column(Integer, default=0)
    status: Mapped[SubmissionStatus] = mapped_column(Enum(SubmissionStatus), default=SubmissionStatus.STARTED)
    answers_snapshot: Mapped[dict] = mapped_column(JSON, default=dict)
    metrics_snapshot: Mapped[dict] = mapped_column(JSON, default=dict)
    snapshot_test_version_json: Mapped[dict] = mapped_column(JSON, default=dict)

    client_identity = relationship("ClientIdentity", back_populates="submissions")
    link = relationship("DistributionLink", back_populates="submissions")
    answers = relationship("Answer", back_populates="submission", cascade="all, delete-orphan")
