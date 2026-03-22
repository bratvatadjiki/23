from time import sleep

from app.db.session import SessionLocal
from app.services.worker_service import WorkerService
from app.core.config import settings


def run_forever():
    notification_ticks = 0
    notification_every = max(1, settings.notifications_poll_interval_seconds // max(1, settings.worker_poll_interval_seconds))
    while True:
        db = SessionLocal()
        try:
            worker = WorkerService(db)
            worker.process_email_queue()
            worker.process_report_queue()
            notification_ticks += 1
            if notification_ticks >= notification_every:
                worker.process_expiry_notifications()
                notification_ticks = 0
        finally:
            db.close()
        sleep(settings.worker_poll_interval_seconds)


if __name__ == '__main__':
    run_forever()
