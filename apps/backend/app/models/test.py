from sqlalchemy import Boolean, Enum, ForeignKey, JSON, String, Text
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.models.base import Base, SoftDeleteMixin, TimestampMixin, UUIDMixin
from app.models.enums import TestStatus


class Test(UUIDMixin, TimestampMixin, SoftDeleteMixin, Base):
    __tablename__ = "tests"

    psychologist_id: Mapped[str] = mapped_column(ForeignKey("users.id", ondelete="CASCADE"), index=True)
    title: Mapped[str] = mapped_column(String(255))
    description: Mapped[str] = mapped_column(Text, default="")
    status: Mapped[TestStatus] = mapped_column(Enum(TestStatus), default=TestStatus.DRAFT)
    allow_client_report_email: Mapped[bool] = mapped_column(Boolean, default=False)
    current_version: Mapped[int] = mapped_column(default=1)
    intake_fields: Mapped[dict] = mapped_column(JSON, default=lambda: {
        "fields": [
            {"code": "full_name", "label": "ФИО", "type": "text", "required": True, "system": True},
            {"code": "email", "label": "E-mail", "type": "email", "required": True, "system": True},
            {"code": "phone", "label": "Телефон", "type": "text", "required": True, "system": True},
        ]
    })

    psychologist = relationship("User", back_populates="tests")
    sections = relationship("TestSection", back_populates="test", cascade="all, delete-orphan")
    scoring_rules = relationship("ScoringRule", back_populates="test", cascade="all, delete-orphan")
    links = relationship("DistributionLink", back_populates="test", cascade="all, delete-orphan")
    report_templates = relationship("ReportTemplate", back_populates="test", cascade="all, delete-orphan")
    versions = relationship("TestVersion", back_populates="test", cascade="all, delete-orphan")
