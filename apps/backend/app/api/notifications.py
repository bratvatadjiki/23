from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.api.deps import require_admin
from app.db.session import get_db
from app.services.notification_service import NotificationService
from app.services.worker_service import WorkerService

router = APIRouter(prefix='/notifications', tags=['notifications'])


@router.get('/expiring-access')
def list_expiring_access(days: int = 3, user=Depends(require_admin), db: Session = Depends(get_db)):
    rows = NotificationService(db).get_expiring_psychologists(days)
    return [
        {
            'psychologist_id': user_row.id,
            'full_name': user_row.full_name,
            'email': user_row.email,
            'access_until': sub.access_until,
        }
        for user_row, sub in rows
    ]


@router.post('/expiring-access/send')
def send_expiring_access(days: int = 3, user=Depends(require_admin), db: Session = Depends(get_db)):
    return NotificationService(db).send_access_expiry_notifications(days)


@router.post('/expiring-access/queue')
def queue_expiring_access(days: int = 3, user=Depends(require_admin), db: Session = Depends(get_db)):
    return NotificationService(db).queue_access_expiry_notifications(days)


@router.post('/expiring-access/run-worker')
def run_expiring_access_worker(days: int = 3, user=Depends(require_admin), db: Session = Depends(get_db)):
    return WorkerService(db).process_expiry_notifications(days)
