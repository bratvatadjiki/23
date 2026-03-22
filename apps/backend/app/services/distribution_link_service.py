import secrets
from datetime import UTC, datetime

from sqlalchemy.orm import Session

from app.models.distribution_link import DistributionLink
from app.models.test import Test


class DistributionLinkService:
    def __init__(self, db: Session):
        self.db = db

    def _get_owned(self, psychologist_id: str, link_id: str) -> DistributionLink:
        link = self.db.query(DistributionLink).filter(
            DistributionLink.id == link_id,
            DistributionLink.psychologist_id == psychologist_id,
            DistributionLink.is_deleted.is_(False),
        ).first()
        if not link:
            raise ValueError("Link not found")
        return link

    def create(self, psychologist_id: str, test_id: str, title: str, max_uses=None, expires_at=None):
        test = self.db.query(Test).filter(Test.id == test_id, Test.psychologist_id == psychologist_id, Test.is_deleted.is_(False)).first()
        if not test:
            raise ValueError("Test not found")
        link = DistributionLink(
            psychologist_id=psychologist_id,
            test_id=test_id,
            title=title,
            token=secrets.token_urlsafe(24),
            max_uses=max_uses,
            expires_at=expires_at,
        )
        self.db.add(link)
        self.db.commit()
        self.db.refresh(link)
        return link

    def list_for_test(self, psychologist_id: str, test_id: str):
        return (
            self.db.query(DistributionLink)
            .filter(DistributionLink.psychologist_id == psychologist_id, DistributionLink.test_id == test_id, DistributionLink.is_deleted.is_(False))
            .order_by(DistributionLink.created_at.desc())
            .all()
        )

    def update(self, psychologist_id: str, link_id: str, payload):
        link = self._get_owned(psychologist_id, link_id)
        data = payload.model_dump(exclude_unset=True)
        for field, value in data.items():
            setattr(link, field, value)
        self.db.commit()
        self.db.refresh(link)
        return link

    def set_active(self, psychologist_id: str, link_id: str, is_active: bool):
        link = self._get_owned(psychologist_id, link_id)
        link.is_active = is_active
        self.db.commit()
        self.db.refresh(link)
        return link

    def get_active_by_token(self, token: str) -> DistributionLink:
        link = self.db.query(DistributionLink).filter(DistributionLink.token == token, DistributionLink.is_deleted.is_(False)).first()
        if not link or not link.is_active:
            raise ValueError("Link not found or inactive")
        now = datetime.now(UTC)
        expires_at = link.expires_at
        if expires_at is not None:
            if expires_at.tzinfo is None:
                expires_at = expires_at.replace(tzinfo=UTC)
            if expires_at < now:
                raise ValueError("Link expired")
        if link.max_uses is not None and link.current_uses >= link.max_uses:
            raise ValueError("Link usage limit exceeded")
        return link
