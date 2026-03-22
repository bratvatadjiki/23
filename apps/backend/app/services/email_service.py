import smtplib
from email.mime.multipart import MIMEMultipart
from email.mime.text import MIMEText

from sqlalchemy.orm import Session

from app.core.config import settings
from app.models.email_job import EmailJob


class EmailService:
    def send_html(self, to_email: str, subject: str, html: str, text: str | None = None):
        msg = MIMEMultipart('alternative')
        msg['Subject'] = subject
        msg['From'] = settings.smtp_sender
        msg['To'] = to_email
        if text:
            msg.attach(MIMEText(text, 'plain', 'utf-8'))
        msg.attach(MIMEText(html, 'html', 'utf-8'))

        if settings.smtp_use_ssl:
            server = smtplib.SMTP_SSL(settings.smtp_host, settings.smtp_port)
        else:
            server = smtplib.SMTP(settings.smtp_host, settings.smtp_port)
        try:
            server.ehlo()
            if settings.smtp_use_tls:
                server.starttls()
                server.ehlo()
            if settings.smtp_username:
                server.login(settings.smtp_username, settings.smtp_password or '')
            server.sendmail(settings.smtp_sender, [to_email], msg.as_string())
        finally:
            server.quit()

    def enqueue_html(self, db: Session, *, recipient_email: str, subject: str, html: str, text: str | None = None, submission_id: str | None = None, created_by_user_id: str | None = None) -> EmailJob:
        job = EmailJob(
            submission_id=submission_id,
            created_by_user_id=created_by_user_id,
            recipient_email=recipient_email,
            subject=subject,
            html_body=html,
            text_body=text or '',
            status='queued',
        )
        db.add(job)
        db.flush()
        return job
