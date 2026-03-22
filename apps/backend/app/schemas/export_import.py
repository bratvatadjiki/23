from pydantic import BaseModel


class TestImportRequest(BaseModel):
    data: dict


class TestImportOut(BaseModel):
    id: str
    psychologist_id: str
    title: str
    description: str
    status: str
    allow_client_report_email: bool
    intake_fields: dict
    sections: list
    scoring_rules: list


class TestExportOut(BaseModel):
    data: dict


class TestCloneRequest(BaseModel):
    title: str | None = None
