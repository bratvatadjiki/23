"""stage5 full schema

Revision ID: 20260321_0001
Revises:
Create Date: 2026-03-21
"""
from alembic import op
from app.models import Base  # noqa
from app.db.session import engine

revision = '20260321_0001'
down_revision = None
branch_labels = None
depends_on = None


def upgrade() -> None:
    bind = op.get_bind()
    Base.metadata.create_all(bind=bind)


def downgrade() -> None:
    bind = op.get_bind()
    Base.metadata.drop_all(bind=bind)
