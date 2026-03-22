from datetime import UTC, datetime
from pathlib import Path

from sqlalchemy.orm import Session

from app.core.config import settings
from app.models.email_job import EmailJob
from app.models.report_job import ReportJob
from app.services.email_service import EmailService
from app.services.job_service import JobService
from app.services.notification_service import NotificationService
from app.services.report_service import ReportService
from app.services.submission_service import SubmissionService


class WorkerService:
    def __init__(self, db: Session):
        self.db = db
        self.email_service = EmailService()
        self.job_service = JobService(db)

    def process_email_queue(self, batch_size: int = 20) -> dict:
        jobs = (
            self.db.query(EmailJob)
            .filter(EmailJob.status.in_(['queued', 'retry']))
            .order_by(EmailJob.created_at.asc())
            .limit(batch_size)
            .all()
        )
        processed = 0
        failed = 0
        for job in jobs:
            try:
                job.status = 'processing'
                job.attempts += 1
                self.db.flush()
                self.email_service.send_html(job.recipient_email, job.subject, job.html_body, job.text_body or None)
                job.status = 'sent'
                job.last_error = None
                self.job_service.audit(
                    actor_user_id=job.created_by_user_id,
                    entity_type='email_job',
                    entity_id=job.id,
                    action='sent',
                    payload={'recipient_email': job.recipient_email},
                )
                processed += 1
            except Exception as exc:
                job.last_error = str(exc)
                job.status = 'failed' if job.attempts >= job.max_attempts else 'retry'
                failed += 1
        self.db.commit()
        self.job_service.mark_job_run('email_queue', status='ok', message=f'processed={processed}, failed={failed}', payload={'processed': processed, 'failed': failed, 'ran_at': datetime.now(UTC).isoformat()})
        self.db.commit()
        return {'processed': processed, 'failed': failed}

    def process_report_queue(self, batch_size: int = 10) -> dict:
        jobs = (
            self.db.query(ReportJob)
            .filter(ReportJob.status.in_(['queued', 'retry']))
            .order_by(ReportJob.created_at.asc())
            .limit(batch_size)
            .all()
        )
        processed = 0
        failed = 0
        Path(settings.docx_storage_path).mkdir(parents=True, exist_ok=True)
        for job in jobs:
            try:
                job.status = 'processing'
                job.attempts += 1
                self.db.flush()
                submission = SubmissionService(self.db).get_submission_by_id(job.submission_id)
                buf = ReportService(self.db).build_docx(submission.test.psychologist_id, job.submission_id, job.audience, template_id=job.template_id)
                file_path = Path(settings.docx_storage_path) / f'{job.id}.docx'
                with open(file_path, 'wb') as f:
                    f.write(buf.getvalue())
                job.file_path = str(file_path)
                job.status = 'done'
                job.last_error = None
                self.job_service.audit(
                    actor_user_id=job.requested_by_user_id,
                    entity_type='report_job',
                    entity_id=job.id,
                    action='generated',
                    payload={'file_path': job.file_path},
                )
                processed += 1
            except Exception as exc:
                job.last_error = str(exc)
                job.status = 'failed' if job.attempts >= job.max_attempts else 'retry'
                failed += 1
        self.db.commit()
        self.job_service.mark_job_run('report_queue', status='ok', message=f'processed={processed}, failed={failed}', payload={'processed': processed, 'failed': failed, 'ran_at': datetime.now(UTC).isoformat()})
        self.db.commit()
        return {'processed': processed, 'failed': failed}

    def process_expiry_notifications(self, days: int | None = None) -> dict:
        svc = NotificationService(self.db)
        result = svc.queue_access_expiry_notifications(days)
        self.job_service.mark_job_run('expiry_notifications', status='ok', message=f"queued={result['queued']}", payload=result)
        self.db.commit()
        return result
