from fastapi import APIRouter, Depends
from sqlalchemy import text
from sqlalchemy.orm import Session

from app.db.session import get_db
from app.models.client_submission import ClientSubmission
from app.models.email_job import EmailJob
from app.models.report_job import ReportJob
from app.models.test import Test

router = APIRouter(prefix="/system", tags=["system"])


@router.get("/health")
def health(db: Session = Depends(get_db)):
    db.execute(text("SELECT 1"))
    return {"status": "ok", "database": "ok"}


@router.get("/metrics")
def metrics(db: Session = Depends(get_db)):
    return {
        "tests_total": db.query(Test).count(),
        "tests_active": db.query(Test).filter(Test.is_deleted.is_(False)).count(),
        "submissions_total": db.query(ClientSubmission).count(),
        "email_jobs_total": db.query(EmailJob).count(),
        "report_jobs_total": db.query(ReportJob).count(),
    }
