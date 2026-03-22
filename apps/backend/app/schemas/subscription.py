from datetime import datetime

from pydantic import BaseModel

from app.models.enums import AccessStatus
from app.schemas.common import ORMModel


class SubscriptionOut(ORMModel):
    id: str
    psychologist_id: str
    status: AccessStatus
    access_until: datetime
    plan_name: str
    notes: str | None


class ExtendAccessRequest(BaseModel):
    access_until: datetime
    notes: str | None = None
