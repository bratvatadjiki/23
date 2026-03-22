from pydantic import BaseModel, EmailStr


class SendReportEmailRequest(BaseModel):
    recipient_email: EmailStr | None = None
    audience: str = "client"
    format: str = "html"
    subject: str | None = None
    message: str | None = None


class EmailSendResult(BaseModel):
    ok: bool
    recipient_email: EmailStr
    subject: str
    detail: str
