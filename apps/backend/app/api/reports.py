from pathlib import Path

from fastapi import APIRouter, Depends, HTTPException, Query
from fastapi.responses import FileResponse, HTMLResponse, StreamingResponse
from sqlalchemy.orm import Session

from app.api.deps import require_admin, require_psychologist
from app.db.session import get_db
from app.schemas.email import EmailSendResult, SendReportEmailRequest
from app.schemas.jobs import EmailJobOut, ReportJobOut
from app.services.audit_service import AuditService
from app.services.email_service import EmailService
from app.services.job_service import JobService
from app.services.report_service import ReportService
from app.services.submission_service import SubmissionService

router = APIRouter(prefix='/reports', tags=['reports'])


def _validate_audience(audience: str):
    if audience not in {'client', 'psychologist'}:
        raise HTTPException(status_code=400, detail='Invalid audience')


@router.get('/submissions/{submission_id}/{audience}/html')
def report_html(submission_id: str, audience: str, template_id: str | None = Query(default=None), user=Depends(require_psychologist), db: Session = Depends(get_db)):
    _validate_audience(audience)
    html = ReportService(db).build_html(user.id, submission_id, audience, template_id=template_id)
    return HTMLResponse(html)


@router.get('/submissions/{submission_id}/{audience}/docx')
def report_docx(submission_id: str, audience: str, template_id: str | None = Query(default=None), user=Depends(require_psychologist), db: Session = Depends(get_db)):
    _validate_audience(audience)
    buf = ReportService(db).build_docx(user.id, submission_id, audience, template_id=template_id)
    filename = f'report-{submission_id}-{audience}.docx'
    return StreamingResponse(
        buf,
        media_type='application/vnd.openxmlformats-officedocument.wordprocessingml.document',
        headers={'Content-Disposition': f'attachment; filename="{filename}"'},
    )


@router.post('/submissions/{submission_id}/send', response_model=EmailJobOut)
def send_report_to_email(
    submission_id: str,
    payload: SendReportEmailRequest,
    user=Depends(require_psychologist),
    db: Session = Depends(get_db),
):
    _validate_audience(payload.audience)
    if payload.format != 'html':
        raise HTTPException(status_code=400, detail='Only html email sending is supported in this version')
    submission = SubmissionService(db).get_submission(user.id, submission_id)
    recipient = payload.recipient_email or submission.client_identity.email
    if not recipient:
        raise HTTPException(status_code=400, detail='Recipient email is missing')
    html = ReportService(db).build_html(user.id, submission_id, payload.audience)
    subject = payload.subject or ('Результаты теста' if payload.audience == 'client' else 'Технический отчёт по тесту')
    job = EmailService().enqueue_html(
        db,
        recipient_email=str(recipient),
        subject=subject,
        html=html,
        text=payload.message,
        submission_id=submission_id,
        created_by_user_id=user.id,
    )
    AuditService(db).log(user.id, 'submission', submission_id, 'queue_report_email', payload={'audience': payload.audience, 'recipient': str(recipient), 'email_job_id': job.id})
    db.commit()
    db.refresh(job)
    return job


@router.post('/submissions/{submission_id}/{audience}/docx-job', response_model=ReportJobOut)
def queue_docx_job(submission_id: str, audience: str, template_id: str | None = Query(default=None), user=Depends(require_psychologist), db: Session = Depends(get_db)):
    _validate_audience(audience)
    SubmissionService(db).get_submission(user.id, submission_id)
    job = JobService(db).queue_report_job(submission_id=submission_id, requested_by_user_id=user.id, audience=audience, format='docx', template_id=template_id)
    AuditService(db).log(user.id, 'submission', submission_id, 'queue_docx_report', payload={'audience': audience, 'report_job_id': job.id})
    db.commit()
    db.refresh(job)
    return job


@router.get('/jobs/report/{job_id}', response_model=ReportJobOut)
def get_report_job(job_id: str, user=Depends(require_psychologist), db: Session = Depends(get_db)):
    job = JobService(db).get_report_job(job_id)
    if not job or job.requested_by_user_id != user.id:
        raise HTTPException(status_code=404, detail='Report job not found')
    return job


@router.get('/jobs/report/{job_id}/download')
def download_report_job(job_id: str, user=Depends(require_psychologist), db: Session = Depends(get_db)):
    job = JobService(db).get_report_job(job_id)
    if not job or job.requested_by_user_id != user.id:
        raise HTTPException(status_code=404, detail='Report job not found')
    if job.status != 'done' or not job.file_path or not Path(job.file_path).exists():
        raise HTTPException(status_code=409, detail='Report file is not ready yet')
    return FileResponse(job.file_path, media_type='application/vnd.openxmlformats-officedocument.wordprocessingml.document', filename=job.download_filename or f'{job.id}.docx')


@router.get('/jobs/email', response_model=list[EmailJobOut])
def list_email_jobs(user=Depends(require_admin), db: Session = Depends(get_db)):
    return JobService(db).list_email_jobs()
