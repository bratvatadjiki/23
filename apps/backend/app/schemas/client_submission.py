from datetime import datetime

from pydantic import BaseModel, EmailStr, Field

from app.models.enums import SubmissionStatus
from app.schemas.common import ORMModel


class ClientIdentityIn(BaseModel):
    full_name: str
    email: EmailStr | None = None
    phone: str | None = None
    birth_date: datetime | None = None
    extra_fields: dict = Field(default_factory=dict)


class PublicAnswerIn(BaseModel):
    question_id: str
    question_code: str
    value: dict


class PublicSubmissionRequest(BaseModel):
    client: ClientIdentityIn
    answers: list[PublicAnswerIn] = Field(default_factory=list)


class ClientIdentityOut(ORMModel):
    id: str
    full_name: str
    email: EmailStr | None
    phone: str | None
    birth_date: datetime | None
    extra_fields: dict


class SubmissionOut(ORMModel):
    id: str
    test_id: str
    link_id: str
    started_at: datetime
    submitted_at: datetime | None
    progress_percent: int
    status: SubmissionStatus
    answers_snapshot: dict
    metrics_snapshot: dict
    client_identity: ClientIdentityOut


class PublicTestOut(BaseModel):
    link_title: str
    test_id: str
    test_title: str
    test_description: str
    intake_fields: dict
    sections: list[dict]
