from datetime import UTC, datetime

from fastapi import Depends, HTTPException, status
from fastapi.security import HTTPAuthorizationCredentials, HTTPBearer
from jose import JWTError, jwt
from sqlalchemy.orm import Session

from app.core.config import settings
from app.db.session import get_db
from app.models.enums import AccessStatus, UserRole
from app.models.subscription import Subscription
from app.models.user import User

bearer = HTTPBearer(auto_error=False)


def get_current_user(
    credentials: HTTPAuthorizationCredentials | None = Depends(bearer),
    db: Session = Depends(get_db),
) -> User:
    if not credentials:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Not authenticated")
    try:
        payload = jwt.decode(credentials.credentials, settings.secret_key, algorithms=[settings.algorithm])
        user_id = payload.get("sub")
    except JWTError as exc:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Invalid token") from exc
    user = db.get(User, user_id)
    if not user:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="User not found")
    return user


def require_admin(user: User = Depends(get_current_user)) -> User:
    if user.role != UserRole.ADMIN:
        raise HTTPException(status_code=status.HTTP_403_FORBIDDEN, detail="Admin only")
    return user


def require_psychologist(user: User = Depends(get_current_user), db: Session = Depends(get_db)) -> User:
    if user.role != UserRole.PSYCHOLOGIST:
        raise HTTPException(status_code=status.HTTP_403_FORBIDDEN, detail="Psychologist only")
    if user.is_blocked:
        raise HTTPException(status_code=status.HTTP_403_FORBIDDEN, detail="User blocked")
    sub = (
        db.query(Subscription)
        .filter(Subscription.psychologist_id == user.id)
        .order_by(Subscription.created_at.desc())
        .first()
    )
    if not sub:
        raise HTTPException(status_code=status.HTTP_403_FORBIDDEN, detail="Access is not configured")
    now = datetime.now(UTC)
    if sub.status == AccessStatus.BLOCKED or sub.access_until < now:
        raise HTTPException(status_code=status.HTTP_403_FORBIDDEN, detail="Access expired")
    return user
