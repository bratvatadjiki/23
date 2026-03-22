from fastapi.encoders import jsonable_encoder
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.api.deps import require_admin
from app.db.session import get_db
from app.models.enums import UserRole
from app.models.subscription import Subscription
from app.models.user import User
from app.schemas.psychologist import PsychologistCreateRequest
from app.schemas.subscription import ExtendAccessRequest, SubscriptionOut
from app.schemas.users import UserOut
from app.services.admin_service import AdminService
from app.services.audit_service import AuditService

router = APIRouter(prefix="/admin", tags=["admin"])


@router.get("/psychologists", response_model=list[UserOut])
def list_psychologists(_: User = Depends(require_admin), db: Session = Depends(get_db)):
    return db.query(User).filter(User.role == UserRole.PSYCHOLOGIST).order_by(User.created_at.desc()).all()


@router.post("/psychologists", response_model=UserOut)
def create_psychologist(
    payload: PsychologistCreateRequest,
    user: User = Depends(require_admin),
    db: Session = Depends(get_db),
):
    try:
        created = AdminService(db).create_psychologist(**payload.model_dump())
        AuditService(db).log(
            user.id,
            "user",
            created.id,
            "create_psychologist",
            payload=jsonable_encoder(payload),
        )
        db.commit()
        return created
    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc


@router.post("/psychologists/{psychologist_id}/extend-access", response_model=SubscriptionOut)
def extend_access(psychologist_id: str, payload: ExtendAccessRequest, user: User = Depends(require_admin), db: Session = Depends(get_db)):
    try:
        subscription = AdminService(db).extend_access(psychologist_id, payload.access_until, payload.notes)
        AuditService(db).log(user.id, "subscription", subscription.id, "extend_access", payload=payload.model_dump(mode="json"))
        db.commit()
        return subscription
    except ValueError as exc:
        raise HTTPException(status_code=404, detail=str(exc)) from exc


@router.post("/psychologists/{psychologist_id}/block", response_model=UserOut)
def block_user(psychologist_id: str, user: User = Depends(require_admin), db: Session = Depends(get_db)):
    try:
        updated = AdminService(db).set_block_state(psychologist_id, True)
        AuditService(db).log(user.id, "user", updated.id, "block")
        db.commit()
        return updated
    except ValueError as exc:
        raise HTTPException(status_code=404, detail=str(exc)) from exc


@router.post("/psychologists/{psychologist_id}/unblock", response_model=UserOut)
def unblock_user(psychologist_id: str, user: User = Depends(require_admin), db: Session = Depends(get_db)):
    try:
        updated = AdminService(db).set_block_state(psychologist_id, False)
        AuditService(db).log(user.id, "user", updated.id, "unblock")
        db.commit()
        return updated
    except ValueError as exc:
        raise HTTPException(status_code=404, detail=str(exc)) from exc


@router.get("/psychologists/{psychologist_id}/subscription", response_model=SubscriptionOut)
def get_subscription(psychologist_id: str, _: User = Depends(require_admin), db: Session = Depends(get_db)):
    sub = (
        db.query(Subscription)
        .filter(Subscription.psychologist_id == psychologist_id)
        .order_by(Subscription.created_at.desc())
        .first()
    )
    if not sub:
        raise HTTPException(status_code=404, detail="Subscription not found")
    return sub
