from sqlalchemy.orm import Session

from app.models.audit_log import AuditLog


class AuditService:
    def __init__(self, db: Session):
        self.db = db

    def log(self, actor_user_id: str | None, entity_type: str, entity_id: str | None, action: str, message: str = "", payload: dict | None = None):
        entry = AuditLog(
            actor_user_id=actor_user_id,
            entity_type=entity_type,
            entity_id=entity_id,
            action=action,
            message=message,
            payload=payload or {},
        )
        self.db.add(entry)
        return entry

    def list_logs(self, actor_user_id: str | None = None, entity_type: str | None = None, entity_id: str | None = None, limit: int = 100):
        query = self.db.query(AuditLog).order_by(AuditLog.created_at.desc())
        if actor_user_id:
            query = query.filter(AuditLog.actor_user_id == actor_user_id)
        if entity_type:
            query = query.filter(AuditLog.entity_type == entity_type)
        if entity_id:
            query = query.filter(AuditLog.entity_id == entity_id)
        return query.limit(limit).all()
