from datetime import datetime

from pydantic import BaseModel, EmailStr, Field

from app.schemas.common import ORMModel


class PsychologistCreateRequest(BaseModel):
    email: EmailStr
    password: str = Field(min_length=8)
    full_name: str
    phone: str
    access_until: datetime


class PsychologistProfileUpdateRequest(BaseModel):
    avatar_url: str | None = None
    bio_markdown: str = ""


class PsychologistProfileOut(ORMModel):
    id: str
    user_id: str
    avatar_url: str | None
    bio_markdown: str
    bio_html: str
    public_slug: str


class PsychologistPublicCardOut(BaseModel):
    full_name: str
    avatar_url: str | None
    bio_html: str
    public_url: str
    qr_url: str
