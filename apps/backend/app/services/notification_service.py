from datetime import UTC, datetime, timedelta

from sqlalchemy.orm import Session

from app.core.config import settings
from app.models.subscription import Subscription
from app.models.user import User
from app.services.email_service import EmailService


class NotificationService:
    def __init__(self, db: Session):
        self.db = db
        self.email_service = EmailService()

    def get_expiring_psychologists(self, days: int | None = None):
        days = settings.expiry_warning_days if days is None else days
        now = datetime.now(UTC)
        until = now + timedelta(days=days)
        return (
            self.db.query(User, Subscription)
            .join(Subscription, Subscription.psychologist_id == User.id)
            .filter(
                User.role == 'psychologist',
                User.is_blocked.is_(False),
                Subscription.access_until >= now,
                Subscription.access_until <= until,
            )
            .order_by(Subscription.access_until.asc())
            .all()
        )

    def send_access_expiry_notifications(self, days: int | None = None):
        results = []
        for user, sub in self.get_expiring_psychologists(days):
            html = f'<p>Здравствуйте, {user.full_name}.</p><p>Доступ к платформе истекает: <b>{sub.access_until}</b>.</p>'
            self.email_service.send_html(user.email, 'Скоро закончится доступ к ProfDNK', html)
            results.append({
                'psychologist_id': user.id,
                'email': user.email,
                'access_until': sub.access_until.isoformat(),
            })
        return results

    def queue_access_expiry_notifications(self, days: int | None = None):
        queued = []
        for user, sub in self.get_expiring_psychologists(days):
            html = f'<p>Здравствуйте, {user.full_name}.</p><p>Доступ к платформе истекает: <b>{sub.access_until}</b>.</p>'
            job = self.email_service.enqueue_html(
                self.db,
                recipient_email=user.email,
                subject='Скоро закончится доступ к ProfDNK',
                html=html,
                text=f'Доступ к платформе истекает: {sub.access_until}',
                created_by_user_id=None,
            )
            queued.append({'psychologist_id': user.id, 'email_job_id': job.id, 'email': user.email})
        self.db.commit()
        return {'queued': len(queued), 'items': queued}
