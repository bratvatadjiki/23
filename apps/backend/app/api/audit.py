from fastapi import APIRouter, Depends, Query
from sqlalchemy.orm import Session

from app.api.deps import require_admin
from app.db.session import get_db
from app.schemas.audit import AuditLogOut
from app.services.audit_service import AuditService

router = APIRouter(prefix="/audit", tags=["audit"])


@router.get("", response_model=list[AuditLogOut])
def list_audit_logs(
    actor_user_id: str | None = Query(default=None),
    entity_type: str | None = Query(default=None),
    entity_id: str | None = Query(default=None),
    limit: int = Query(default=100, le=500),
    user=Depends(require_admin),
    db: Session = Depends(get_db),
):
    return AuditService(db).list_logs(actor_user_id=actor_user_id, entity_type=entity_type, entity_id=entity_id, limit=limit)
