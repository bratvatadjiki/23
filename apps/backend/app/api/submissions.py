from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.orm import Session

from app.api.deps import require_psychologist
from app.db.session import get_db
from app.schemas.client_submission import SubmissionOut
from app.services.submission_service import SubmissionService

router = APIRouter(prefix="", tags=["submissions"])


@router.get("/tests/{test_id}/submissions", response_model=list[SubmissionOut])
def list_submissions(
    test_id: str,
    link_id: str | None = Query(default=None),
    full_name: str | None = Query(default=None),
    email: str | None = Query(default=None),
    phone: str | None = Query(default=None),
    user=Depends(require_psychologist),
    db: Session = Depends(get_db),
):
    return SubmissionService(db).list_submissions(user.id, test_id, link_id, full_name, email, phone)


@router.get("/submissions/{submission_id}", response_model=SubmissionOut)
def get_submission(submission_id: str, user=Depends(require_psychologist), db: Session = Depends(get_db)):
    try:
        return SubmissionService(db).get_submission(user.id, submission_id)
    except ValueError as exc:
        raise HTTPException(status_code=404, detail=str(exc)) from exc
