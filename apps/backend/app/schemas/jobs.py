from datetime import datetime

from pydantic import BaseModel, EmailStr


class EmailJobOut(BaseModel):
    id: str
    recipient_email: EmailStr
    subject: str
    status: str
    attempts: int
    max_attempts: int
    last_error: str | None = None
    created_at: datetime

    model_config = {'from_attributes': True}


class ReportJobOut(BaseModel):
    id: str
    submission_id: str
    audience: str
    format: str
    status: str
    file_path: str | None = None
    download_filename: str | None = None
    attempts: int
    max_attempts: int
    last_error: str | None = None
    created_at: datetime

    model_config = {'from_attributes': True}
