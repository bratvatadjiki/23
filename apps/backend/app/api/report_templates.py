from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.orm import Session

from app.api.deps import require_psychologist
from app.db.session import get_db
from app.schemas.report_template import ReportTemplateCreateRequest, ReportTemplateOut, ReportTemplateUpdateRequest
from app.services.audit_service import AuditService
from app.services.report_template_service import ReportTemplateService

router = APIRouter(prefix="/tests/{test_id}/report-templates", tags=["report-templates"])


@router.get("", response_model=list[ReportTemplateOut])
def list_report_templates(
    test_id: str,
    audience: str | None = Query(default=None),
    user=Depends(require_psychologist),
    db: Session = Depends(get_db),
):
    try:
        return ReportTemplateService(db).list_templates(user.id, test_id, audience)
    except ValueError as exc:
        raise HTTPException(status_code=404, detail=str(exc)) from exc


@router.post("", response_model=ReportTemplateOut)
def create_report_template(test_id: str, payload: ReportTemplateCreateRequest, user=Depends(require_psychologist), db: Session = Depends(get_db)):
    try:
        item = ReportTemplateService(db).create_template(user.id, test_id, payload)
        AuditService(db).log(user.id, "test", test_id, "create_report_template", payload={"template_id": item.id, "audience": item.audience})
        db.commit()
        return item
    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc


@router.get("/{template_id}", response_model=ReportTemplateOut)
def get_report_template(test_id: str, template_id: str, user=Depends(require_psychologist), db: Session = Depends(get_db)):
    try:
        return ReportTemplateService(db).get_template(user.id, test_id, template_id)
    except ValueError as exc:
        raise HTTPException(status_code=404, detail=str(exc)) from exc


@router.patch("/{template_id}", response_model=ReportTemplateOut)
def update_report_template(test_id: str, template_id: str, payload: ReportTemplateUpdateRequest, user=Depends(require_psychologist), db: Session = Depends(get_db)):
    try:
        item = ReportTemplateService(db).update_template(user.id, test_id, template_id, payload)
        AuditService(db).log(user.id, "test", test_id, "update_report_template", payload={"template_id": item.id})
        db.commit()
        return item
    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc


@router.delete("/{template_id}")
def delete_report_template(test_id: str, template_id: str, user=Depends(require_psychologist), db: Session = Depends(get_db)):
    try:
        ReportTemplateService(db).delete_template(user.id, test_id, template_id)
        AuditService(db).log(user.id, "test", test_id, "delete_report_template", payload={"template_id": template_id})
        db.commit()
        return {"ok": True}
    except ValueError as exc:
        raise HTTPException(status_code=404, detail=str(exc)) from exc
