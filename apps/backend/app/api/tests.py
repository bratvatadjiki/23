from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.api.deps import require_psychologist
from app.db.session import get_db
from app.schemas.common import MessageOut
from app.schemas.export_import import TestCloneRequest, TestExportOut, TestImportRequest, TestImportOut
from app.schemas.test import TestBulkActionRequest, TestDetailOut, TestOut, TestUpdateRequest, TestVersionOut, TestCreateRequest
from app.services.export_import_service import ExportImportService
from app.services.test_service import TestService
from app.models.user import User

router = APIRouter(prefix="/tests", tags=["tests"])


@router.get("", response_model=list[TestOut])
def list_tests(include_deleted: bool = False, user=Depends(require_psychologist), db: Session = Depends(get_db)):
    return TestService(db).get_list(user.id, include_deleted=include_deleted)


@router.post("", response_model=TestDetailOut)
def create_test(payload: TestCreateRequest, user=Depends(require_psychologist), db: Session = Depends(get_db)):
    try:
        return TestService(db).create_test(user.id, payload)
    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc


@router.get("/{test_id}", response_model=TestDetailOut)
def get_test(test_id: str, user=Depends(require_psychologist), db: Session = Depends(get_db)):
    try:
        return TestService(db).get_detail(test_id, user.id)
    except ValueError as exc:
        raise HTTPException(status_code=404, detail=str(exc)) from exc


@router.patch("/{test_id}", response_model=TestDetailOut)
def update_test(test_id: str, payload: TestUpdateRequest, user=Depends(require_psychologist), db: Session = Depends(get_db)):
    try:
        return TestService(db).update_test(test_id, user.id, payload)
    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc


@router.delete("/{test_id}", response_model=MessageOut)
def soft_delete_test(test_id: str, user=Depends(require_psychologist), db: Session = Depends(get_db)):
    try:
        TestService(db).soft_delete(test_id, user.id)
        return MessageOut(message="Test deleted")
    except ValueError as exc:
        raise HTTPException(status_code=404, detail=str(exc)) from exc


@router.post("/{test_id}/restore", response_model=TestDetailOut)
def restore_test(test_id: str, user=Depends(require_psychologist), db: Session = Depends(get_db)):
    try:
        return TestService(db).restore(test_id, user.id)
    except ValueError as exc:
        raise HTTPException(status_code=404, detail=str(exc)) from exc


@router.post("/bulk")
def bulk_action(payload: TestBulkActionRequest, user=Depends(require_psychologist), db: Session = Depends(get_db)):
    try:
        return TestService(db).bulk_action(user.id, payload)
    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc


@router.get("/{test_id}/versions", response_model=list[TestVersionOut])
def list_versions(test_id: str, user=Depends(require_psychologist), db: Session = Depends(get_db)):
    try:
        return TestService(db).list_versions(test_id, user.id)
    except ValueError as exc:
        raise HTTPException(status_code=404, detail=str(exc)) from exc


@router.post("/{test_id}/clone", response_model=TestDetailOut)
def clone_test(test_id: str, payload: TestCloneRequest, user=Depends(require_psychologist), db: Session = Depends(get_db)):
    try:
        return TestService(db).clone_test(test_id, user.id, payload.title)
    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc


@router.get("/{test_id}/export", response_model=TestExportOut)
def export_test(test_id: str, user=Depends(require_psychologist), db: Session = Depends(get_db)):
    try:
        return TestExportOut(data=ExportImportService(db).export_test(user.id, test_id))
    except ValueError as exc:
        raise HTTPException(status_code=404, detail=str(exc)) from exc


@router.post("/import", response_model=TestImportOut)
def import_test(
    payload: TestImportRequest,
    user: User = Depends(require_psychologist),
    db: Session = Depends(get_db),
):
    try:
        result = ExportImportService(db).import_test(user.id, payload.data)
        db.commit()
        return result
    except Exception:
        db.rollback()
        raise
