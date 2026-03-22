from pydantic import BaseModel

from app.schemas.common import ORMModel


class ScoringRuleIn(BaseModel):
    code: str
    title: str
    formula: str
    interpretation: str | None = None
    order_index: int = 0


class ScoringRuleOut(ORMModel):
    id: str
    code: str
    title: str
    formula: str
    interpretation: str | None
    order_index: int
