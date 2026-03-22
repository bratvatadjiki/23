from datetime import datetime

from pydantic import BaseModel, EmailStr

from app.models.enums import UserRole
from app.schemas.common import ORMModel


class UserOut(ORMModel):
    id: str
    email: EmailStr
    full_name: str
    phone: str
    role: UserRole
    is_active: bool
    is_blocked: bool
    created_at: datetime
    updated_at: datetime
