from sqlalchemy.orm import Session

from app.core.security import get_password_hash
from app.models.enums import AccessStatus, UserRole
from app.models.psychologist_profile import PsychologistProfile
from app.models.subscription import Subscription
from app.models.user import User
from app.utils.slugify import slugify


class AdminService:
    def __init__(self, db: Session):
        self.db = db

    def create_psychologist(self, email: str, password: str, full_name: str, phone: str, access_until):
        existing = self.db.query(User).filter(User.email == email).first()
        if existing:
            raise ValueError("User with this e-mail already exists")

        user = User(
            email=email,
            password_hash=get_password_hash(password),
            full_name=full_name,
            phone=phone,
            role=UserRole.PSYCHOLOGIST,
        )
        self.db.add(user)
        self.db.flush()

        profile = PsychologistProfile(user_id=user.id, public_slug=slugify(full_name))
        subscription = Subscription(
            psychologist_id=user.id,
            access_until=access_until,
            status=AccessStatus.ACTIVE,
        )
        self.db.add_all([profile, subscription])
        self.db.commit()
        self.db.refresh(user)
        return user

    def extend_access(self, psychologist_id: str, access_until, notes: str | None = None):
        sub = (
            self.db.query(Subscription)
            .filter(Subscription.psychologist_id == psychologist_id)
            .order_by(Subscription.created_at.desc())
            .first()
        )
        if not sub:
            raise ValueError("Subscription not found")
        sub.access_until = access_until
        sub.status = AccessStatus.ACTIVE
        sub.notes = notes
        self.db.commit()
        self.db.refresh(sub)
        return sub

    def set_block_state(self, psychologist_id: str, is_blocked: bool):
        user = self.db.get(User, psychologist_id)
        if not user or user.role != UserRole.PSYCHOLOGIST:
            raise ValueError("Psychologist not found")
        user.is_blocked = is_blocked
        sub = (
            self.db.query(Subscription)
            .filter(Subscription.psychologist_id == psychologist_id)
            .order_by(Subscription.created_at.desc())
            .first()
        )
        if sub:
            sub.status = AccessStatus.BLOCKED if is_blocked else AccessStatus.ACTIVE
        self.db.commit()
        self.db.refresh(user)
        return user
