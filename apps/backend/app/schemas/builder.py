from pydantic import BaseModel, Field

from app.schemas.common import ORMModel
from app.schemas.question import QuestionIn, QuestionOptionIn, QuestionOptionOut, QuestionOut


class SectionCreateRequest(BaseModel):
    title: str
    description: str = ""
    order_index: int = 0


class SectionUpdateRequest(BaseModel):
    title: str | None = None
    description: str | None = None
    order_index: int | None = None


class SectionOut(ORMModel):
    id: str
    test_id: str
    title: str
    description: str
    order_index: int
    is_deleted: bool


class QuestionCreateRequest(QuestionIn):
    pass


class QuestionUpdateRequest(BaseModel):
    code: str | None = None
    title: str | None = None
    description: str | None = None
    required: bool | None = None
    order_index: int | None = None
    settings: dict | None = None


class QuestionOptionCreateRequest(QuestionOptionIn):
    pass


class QuestionOptionUpdateRequest(BaseModel):
    label: str | None = None
    value: str | None = None
    score_value: float | None = None
    color_hex: str | None = None
    order_index: int | None = None


class QuestionWithOptionsOut(QuestionOut):
    is_deleted: bool
    options: list[QuestionOptionOut] = Field(default_factory=list)
