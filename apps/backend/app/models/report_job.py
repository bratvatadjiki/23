from sqlalchemy import ForeignKey, String, Text
from sqlalchemy.orm import Mapped, mapped_column

from app.models.base import Base, TimestampMixin, UUIDMixin


class ReportJob(UUIDMixin, TimestampMixin, Base):
    __tablename__ = 'report_jobs'

    submission_id: Mapped[str] = mapped_column(ForeignKey('client_submissions.id', ondelete='CASCADE'), index=True)
    requested_by_user_id: Mapped[str | None] = mapped_column(ForeignKey('users.id', ondelete='SET NULL'), nullable=True, index=True)
    audience: Mapped[str] = mapped_column(String(30), index=True)
    format: Mapped[str] = mapped_column(String(20), index=True)
    template_id: Mapped[str | None] = mapped_column(ForeignKey('report_templates.id', ondelete='SET NULL'), nullable=True)
    status: Mapped[str] = mapped_column(String(30), default='queued', index=True)
    file_path: Mapped[str | None] = mapped_column(Text, nullable=True)
    download_filename: Mapped[str | None] = mapped_column(String(255), nullable=True)
    attempts: Mapped[int] = mapped_column(default=0)
    max_attempts: Mapped[int] = mapped_column(default=3)
    last_error: Mapped[str | None] = mapped_column(Text, nullable=True)
