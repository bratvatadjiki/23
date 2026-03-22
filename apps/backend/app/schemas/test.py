from datetime import datetime

from pydantic import BaseModel, Field

from app.models.enums import TestStatus
from app.schemas.common import ORMModel
from app.schemas.question import QuestionIn, QuestionOut
from app.schemas.report_template import ReportTemplateOut
from app.schemas.scoring import ScoringRuleIn, ScoringRuleOut


class IntakeFieldIn(BaseModel):
    code: str
    label: str
    type: str = "text"
    required: bool = False
    system: bool = False


class IntakeFieldsIn(BaseModel):
    fields: list[IntakeFieldIn] = Field(default_factory=list)


class SectionIn(BaseModel):
    title: str
    description: str = ""
    order_index: int = 0
    questions: list[QuestionIn] = Field(default_factory=list)


class SectionOut(ORMModel):
    id: str
    title: str
    description: str
    order_index: int
    questions: list[QuestionOut]


class TestCreateRequest(BaseModel):
    title: str
    description: str = ""
    allow_client_report_email: bool = False
    intake_fields: dict | None = None
    sections: list[SectionIn] = Field(default_factory=list)
    scoring_rules: list[ScoringRuleIn] = Field(default_factory=list)


class TestUpdateRequest(BaseModel):
    title: str | None = None
    description: str | None = None
    status: TestStatus | None = None
    allow_client_report_email: bool | None = None
    intake_fields: dict | None = None


class TestBulkActionRequest(BaseModel):
    test_ids: list[str] = Field(default_factory=list)
    action: str


class TestVersionOut(ORMModel):
    id: str
    test_id: str
    version_number: int
    snapshot: dict
    created_at: datetime
    updated_at: datetime


class TestOut(ORMModel):
    id: str
    psychologist_id: str
    title: str
    description: str
    status: TestStatus
    allow_client_report_email: bool
    current_version: int
    is_deleted: bool
    intake_fields: dict
    created_at: datetime
    updated_at: datetime


class TestDetailOut(TestOut):
    sections: list[SectionOut]
    scoring_rules: list[ScoringRuleOut]
    report_templates: list[ReportTemplateOut] = Field(default_factory=list)
    versions: list[TestVersionOut] = Field(default_factory=list)
