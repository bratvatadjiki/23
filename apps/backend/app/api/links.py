from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.api.deps import require_psychologist
from app.db.session import get_db
from app.schemas.distribution_link import DistributionLinkCreateRequest, DistributionLinkOut, DistributionLinkUpdateRequest
from app.services.audit_service import AuditService
from app.services.distribution_link_service import DistributionLinkService
from app.utils.public_url import public_test_url

router = APIRouter(prefix="", tags=["links"])


@router.get("/tests/{test_id}/links", response_model=list[DistributionLinkOut])
def list_links(test_id: str, user=Depends(require_psychologist), db: Session = Depends(get_db)):
    links = DistributionLinkService(db).list_for_test(user.id, test_id)
    return [DistributionLinkOut(**link.__dict__, public_url=public_test_url(link.token)) for link in links]


@router.post("/tests/{test_id}/links", response_model=DistributionLinkOut)
def create_link(test_id: str, payload: DistributionLinkCreateRequest, user=Depends(require_psychologist), db: Session = Depends(get_db)):
    try:
        link = DistributionLinkService(db).create(user.id, test_id, payload.title, payload.max_uses, payload.expires_at)
        AuditService(db).log(user.id, "distribution_link", link.id, "create", payload=payload.model_dump())
        db.commit()
        return DistributionLinkOut(**link.__dict__, public_url=public_test_url(link.token))
    except ValueError as exc:
        raise HTTPException(status_code=404, detail=str(exc)) from exc


@router.patch("/links/{link_id}", response_model=DistributionLinkOut)
def update_link(link_id: str, payload: DistributionLinkUpdateRequest, user=Depends(require_psychologist), db: Session = Depends(get_db)):
    try:
        link = DistributionLinkService(db).update(user.id, link_id, payload)
        AuditService(db).log(user.id, "distribution_link", link.id, "update", payload=payload.model_dump(exclude_unset=True))
        db.commit()
        return DistributionLinkOut(**link.__dict__, public_url=public_test_url(link.token))
    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc


@router.post("/links/{link_id}/disable", response_model=DistributionLinkOut)
def disable_link(link_id: str, user=Depends(require_psychologist), db: Session = Depends(get_db)):
    try:
        link = DistributionLinkService(db).set_active(user.id, link_id, False)
        AuditService(db).log(user.id, "distribution_link", link.id, "disable")
        db.commit()
        return DistributionLinkOut(**link.__dict__, public_url=public_test_url(link.token))
    except ValueError as exc:
        raise HTTPException(status_code=404, detail=str(exc)) from exc


@router.post("/links/{link_id}/enable", response_model=DistributionLinkOut)
def enable_link(link_id: str, user=Depends(require_psychologist), db: Session = Depends(get_db)):
    try:
        link = DistributionLinkService(db).set_active(user.id, link_id, True)
        AuditService(db).log(user.id, "distribution_link", link.id, "enable")
        db.commit()
        return DistributionLinkOut(**link.__dict__, public_url=public_test_url(link.token))
    except ValueError as exc:
        raise HTTPException(status_code=404, detail=str(exc)) from exc
