from datetime import UTC, datetime

from sqlalchemy.orm import Session

from app.models.audit_log import AuditLog
from app.models.email_job import EmailJob
from app.models.job_run import JobRun
from app.models.report_job import ReportJob


class JobService:
    def __init__(self, db: Session):
        self.db = db

    def queue_report_job(self, *, submission_id: str, requested_by_user_id: str | None, audience: str, format: str, template_id: str | None = None) -> ReportJob:
        job = ReportJob(
            submission_id=submission_id,
            requested_by_user_id=requested_by_user_id,
            audience=audience,
            format=format,
            template_id=template_id,
            status='queued',
            download_filename=f'report-{submission_id}-{audience}.{format}',
        )
        self.db.add(job)
        self.db.flush()
        return job

    def get_report_job(self, job_id: str) -> ReportJob | None:
        return self.db.query(ReportJob).filter(ReportJob.id == job_id).first()

    def list_report_jobs(self, requested_by_user_id: str | None = None, limit: int = 50):
        q = self.db.query(ReportJob)
        if requested_by_user_id:
            q = q.filter(ReportJob.requested_by_user_id == requested_by_user_id)
        return q.order_by(ReportJob.created_at.desc()).limit(limit).all()

    def list_email_jobs(self, limit: int = 50):
        return self.db.query(EmailJob).order_by(EmailJob.created_at.desc()).limit(limit).all()

    def get_or_create_job_run(self, job_name: str) -> JobRun:
        row = self.db.query(JobRun).filter(JobRun.job_name == job_name).first()
        if not row:
            row = JobRun(job_name=job_name, status='idle')
            self.db.add(row)
            self.db.flush()
        return row

    def mark_job_run(self, job_name: str, *, status: str, message: str | None = None, payload: dict | None = None):
        row = self.get_or_create_job_run(job_name)
        row.status = status
        row.last_run_message = message
        row.payload = payload or {}
        row.updated_at = datetime.now(UTC)
        self.db.add(row)
        self.db.flush()
        return row

    def audit(self, *, actor_user_id: str | None, entity_type: str, entity_id: str | None, action: str, message: str = '', payload: dict | None = None):
        self.db.add(AuditLog(
            actor_user_id=actor_user_id,
            entity_type=entity_type,
            entity_id=entity_id,
            action=action,
            message=message,
            payload=payload or {},
        ))
        self.db.flush()
