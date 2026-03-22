from datetime import datetime

from pydantic import BaseModel, Field, field_validator

from app.schemas.common import ORMModel

ALLOWED_BLOCK_TYPES = {
    "title",
    "paragraph",
    "client_info",
    "metrics_table",
    "answers_table",
    "chart",
    "interpretation",
    "spacer",
}


class ReportBlockIn(BaseModel):
    id: str | None = None
    type: str
    config: dict = Field(default_factory=dict)
    order_index: int = 0

    @field_validator("type")
    @classmethod
    def validate_type(cls, value: str) -> str:
        if value not in ALLOWED_BLOCK_TYPES:
            raise ValueError(f"Unsupported report block type: {value}")
        return value


class ReportTemplateCreateRequest(BaseModel):
    audience: str
    title: str
    description: str = ""
    is_default: bool = False
    layout: list[ReportBlockIn] = Field(default_factory=list)

    @field_validator("audience")
    @classmethod
    def validate_audience(cls, value: str) -> str:
        if value not in {"client", "psychologist"}:
            raise ValueError("audience must be client or psychologist")
        return value


class ReportTemplateUpdateRequest(BaseModel):
    title: str | None = None
    description: str | None = None
    is_default: bool | None = None
    layout: list[ReportBlockIn] | None = None


class ReportTemplateOut(ORMModel):
    id: str
    test_id: str
    audience: str
    title: str
    description: str
    is_default: bool
    layout: list[dict]
    created_at: datetime
    updated_at: datetime
