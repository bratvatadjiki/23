from datetime import datetime

from app.schemas.common import ORMModel


class AuditLogOut(ORMModel):
    id: str
    actor_user_id: str | None
    entity_type: str
    entity_id: str | None
    action: str
    message: str
    payload: dict
    created_at: datetime
    updated_at: datetime
