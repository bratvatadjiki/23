from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.api.deps import require_psychologist
from app.db.session import get_db
from app.schemas.builder import (
    QuestionCreateRequest,
    QuestionOptionCreateRequest,
    QuestionOptionUpdateRequest,
    QuestionUpdateRequest,
    QuestionWithOptionsOut,
    SectionCreateRequest,
    SectionOut,
    SectionUpdateRequest,
)
from app.schemas.question import QuestionOptionOut
from app.services.audit_service import AuditService
from app.services.builder_service import BuilderService

router = APIRouter(prefix="", tags=["builder"])


@router.post("/tests/{test_id}/sections", response_model=SectionOut)
def create_section(test_id: str, payload: SectionCreateRequest, user=Depends(require_psychologist), db: Session = Depends(get_db)):
    try:
        section = BuilderService(db).create_section(user.id, test_id, payload)
        AuditService(db).log(user.id, "test_section", section.id, "create", payload=payload.model_dump())
        db.commit()
        return section
    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc


@router.patch("/tests/{test_id}/sections/{section_id}", response_model=SectionOut)
def update_section(test_id: str, section_id: str, payload: SectionUpdateRequest, user=Depends(require_psychologist), db: Session = Depends(get_db)):
    try:
        section = BuilderService(db).update_section(user.id, test_id, section_id, payload)
        AuditService(db).log(user.id, "test_section", section.id, "update", payload=payload.model_dump(exclude_unset=True))
        db.commit()
        return section
    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc


@router.delete("/tests/{test_id}/sections/{section_id}")
def delete_section(test_id: str, section_id: str, user=Depends(require_psychologist), db: Session = Depends(get_db)):
    try:
        BuilderService(db).delete_section(user.id, test_id, section_id)
        AuditService(db).log(user.id, "test_section", section_id, "delete")
        db.commit()
        return {"ok": True}
    except ValueError as exc:
        raise HTTPException(status_code=404, detail=str(exc)) from exc


@router.post("/tests/{test_id}/sections/{section_id}/questions", response_model=QuestionWithOptionsOut)
def create_question(test_id: str, section_id: str, payload: QuestionCreateRequest, user=Depends(require_psychologist), db: Session = Depends(get_db)):
    try:
        question = BuilderService(db).create_question(user.id, test_id, section_id, payload)
        AuditService(db).log(user.id, "question", question.id, "create", payload=payload.model_dump())
        db.commit()
        return question
    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc


@router.patch("/tests/{test_id}/questions/{question_id}", response_model=QuestionWithOptionsOut)
def update_question(test_id: str, question_id: str, payload: QuestionUpdateRequest, user=Depends(require_psychologist), db: Session = Depends(get_db)):
    try:
        question = BuilderService(db).update_question(user.id, test_id, question_id, payload)
        AuditService(db).log(user.id, "question", question.id, "update", payload=payload.model_dump(exclude_unset=True))
        db.commit()
        return question
    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc


@router.delete("/tests/{test_id}/questions/{question_id}")
def delete_question(test_id: str, question_id: str, user=Depends(require_psychologist), db: Session = Depends(get_db)):
    try:
        BuilderService(db).delete_question(user.id, test_id, question_id)
        AuditService(db).log(user.id, "question", question_id, "delete")
        db.commit()
        return {"ok": True}
    except ValueError as exc:
        raise HTTPException(status_code=404, detail=str(exc)) from exc


@router.post("/tests/{test_id}/questions/{question_id}/options", response_model=QuestionOptionOut)
def create_option(test_id: str, question_id: str, payload: QuestionOptionCreateRequest, user=Depends(require_psychologist), db: Session = Depends(get_db)):
    try:
        option = BuilderService(db).create_option(user.id, test_id, question_id, payload)
        AuditService(db).log(user.id, "question_option", option.id, "create", payload=payload.model_dump())
        db.commit()
        return option
    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc


@router.patch("/tests/{test_id}/options/{option_id}", response_model=QuestionOptionOut)
def update_option(test_id: str, option_id: str, payload: QuestionOptionUpdateRequest, user=Depends(require_psychologist), db: Session = Depends(get_db)):
    try:
        option = BuilderService(db).update_option(user.id, test_id, option_id, payload)
        AuditService(db).log(user.id, "question_option", option.id, "update", payload=payload.model_dump(exclude_unset=True))
        db.commit()
        return option
    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc


@router.delete("/tests/{test_id}/options/{option_id}")
def delete_option(test_id: str, option_id: str, user=Depends(require_psychologist), db: Session = Depends(get_db)):
    try:
        BuilderService(db).delete_option(user.id, test_id, option_id)
        AuditService(db).log(user.id, "question_option", option_id, "delete")
        db.commit()
        return {"ok": True}
    except ValueError as exc:
        raise HTTPException(status_code=404, detail=str(exc)) from exc
