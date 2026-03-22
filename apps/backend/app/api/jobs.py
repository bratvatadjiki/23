from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.api.deps import require_admin
from app.db.session import get_db
from app.models.job_run import JobRun

router = APIRouter(prefix='/jobs', tags=['jobs'])


@router.get('/runs')
def list_job_runs(user=Depends(require_admin), db: Session = Depends(get_db)):
    rows = db.query(JobRun).order_by(JobRun.updated_at.desc()).all()
    return [
        {
            'id': row.id,
            'job_name': row.job_name,
            'status': row.status,
            'last_run_message': row.last_run_message,
            'payload': row.payload,
            'updated_at': row.updated_at,
        }
        for row in rows
    ]
