import io

import qrcode
from fastapi import APIRouter, Depends, HTTPException
from fastapi.responses import StreamingResponse
from sqlalchemy.orm import Session

from app.db.session import get_db
from app.schemas.client_submission import PublicSubmissionRequest, PublicTestOut, SubmissionOut
from app.services.submission_service import SubmissionService

router = APIRouter(prefix="/public", tags=["public"])


@router.get("/links/{token}", response_model=PublicTestOut)
def get_public_test(token: str, db: Session = Depends(get_db)):
    try:
        link, test, sections = SubmissionService(db).get_public_test(token)
        return PublicTestOut(
            link_title=link.title,
            test_id=test.id,
            test_title=test.title,
            test_description=test.description,
            intake_fields=test.intake_fields,
            sections=sections,
        )
    except ValueError as exc:
        raise HTTPException(status_code=404, detail=str(exc)) from exc


@router.post("/links/{token}/submit", response_model=SubmissionOut)
def submit_public_test(token: str, payload: PublicSubmissionRequest, db: Session = Depends(get_db)):
    try:
        return SubmissionService(db).submit_public(token, payload)
    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc


@router.get("/qr")
def get_qr(value: str):
    img = qrcode.make(value)
    buf = io.BytesIO()
    img.save(buf, format="PNG")
    buf.seek(0)
    return StreamingResponse(buf, media_type="image/png")
