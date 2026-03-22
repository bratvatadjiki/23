from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.api.deps import require_psychologist
from app.db.session import get_db
from app.schemas.psychologist import (
    PsychologistProfileOut,
    PsychologistProfileUpdateRequest,
    PsychologistPublicCardOut,
)
from app.services.psychologist_service import PsychologistService
from app.utils.public_url import psychologist_public_url

router = APIRouter(prefix="/psychologist", tags=["psychologist"])


@router.get("/profile", response_model=PsychologistProfileOut)
def get_profile(user=Depends(require_psychologist), db: Session = Depends(get_db)):
    try:
        return PsychologistService(db).get_profile(user.id)
    except ValueError as exc:
        raise HTTPException(status_code=404, detail=str(exc)) from exc


@router.patch("/profile", response_model=PsychologistProfileOut)
def update_profile(payload: PsychologistProfileUpdateRequest, user=Depends(require_psychologist), db: Session = Depends(get_db)):
    try:
        return PsychologistService(db).update_profile(user.id, payload.avatar_url, payload.bio_markdown)
    except ValueError as exc:
        raise HTTPException(status_code=404, detail=str(exc)) from exc


@router.get("/public/{slug}", response_model=PsychologistPublicCardOut)
def public_card(slug: str, db: Session = Depends(get_db)):
    try:
        user, profile = PsychologistService(db).get_public_card(slug)
    except ValueError as exc:
        raise HTTPException(status_code=404, detail=str(exc)) from exc
    url = psychologist_public_url(slug)
    return PsychologistPublicCardOut(
        full_name=user.full_name,
        avatar_url=profile.avatar_url,
        bio_html=profile.bio_html,
        public_url=url,
        qr_url=f"/api/v1/public/qr?value={url}",
    )
