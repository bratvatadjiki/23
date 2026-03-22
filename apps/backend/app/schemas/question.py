from pydantic import BaseModel, Field

from app.models.enums import QuestionType
from app.schemas.common import ORMModel


class QuestionOptionIn(BaseModel):
    label: str
    value: str
    score_value: float = 0
    color_hex: str | None = None
    order_index: int = 0


class QuestionOptionOut(ORMModel):
    id: str
    label: str
    value: str
    score_value: float
    color_hex: str | None
    order_index: int


class QuestionIn(BaseModel):
    code: str
    type: QuestionType
    title: str
    description: str = ""
    required: bool = False
    order_index: int = 0
    settings: dict = Field(default_factory=dict)
    options: list[QuestionOptionIn] = Field(default_factory=list)


class QuestionOut(ORMModel):
    id: str
    code: str
    type: QuestionType
    title: str
    description: str
    required: bool
    order_index: int
    settings: dict
    options: list[QuestionOptionOut]
