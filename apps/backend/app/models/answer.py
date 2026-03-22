from sqlalchemy import Float, ForeignKey, JSON, String
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.models.base import Base, TimestampMixin, UUIDMixin


class Answer(UUIDMixin, TimestampMixin, Base):
    __tablename__ = "answers"

    submission_id: Mapped[str] = mapped_column(ForeignKey("client_submissions.id", ondelete="CASCADE"), index=True)
    question_id: Mapped[str] = mapped_column(ForeignKey("questions.id", ondelete="CASCADE"), index=True)
    question_code: Mapped[str] = mapped_column(String(64), index=True)
    raw_value: Mapped[dict] = mapped_column(JSON, default=dict)
    normalized_value: Mapped[str | None] = mapped_column(String(255), nullable=True)
    score_value: Mapped[float] = mapped_column(Float, default=0.0)

    submission = relationship("ClientSubmission", back_populates="answers")
