import os
import sys
from pathlib import Path
from datetime import UTC, datetime, timedelta

import pytest
from fastapi.testclient import TestClient

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

os.environ.setdefault("DATABASE_URL_OVERRIDE", "sqlite+pysqlite:///:memory:")
os.environ.setdefault("SECRET_KEY", "test-secret")

from app.main import create_app  # noqa: E402
from app.db.session import engine  # noqa: E402
from app.models import Base  # noqa: E402
from app.services.admin_service import AdminService  # noqa: E402


@pytest.fixture()
def client():
    Base.metadata.drop_all(bind=engine)
    Base.metadata.create_all(bind=engine)
    app = create_app()
    with TestClient(app) as test_client:
        yield test_client


@pytest.fixture()
def admin_token(client):
    from app.core.security import get_password_hash
    from app.db.session import SessionLocal
    from app.models.enums import UserRole
    from app.models.user import User

    db = SessionLocal()
    admin = User(
        email="admin@test.local",
        password_hash=get_password_hash("admin12345"),
        full_name="Admin",
        phone="+100000000",
        role=UserRole.ADMIN,
    )
    db.add(admin)
    db.commit()
    db.close()

    response = client.post("/api/v1/auth/login", json={"email": "admin@test.local", "password": "admin12345"})
    assert response.status_code == 200, response.text
    return response.json()["access_token"]


@pytest.fixture()
def psychologist_token(client, admin_token):
    payload = {
        "email": "psy@test.local",
        "password": "psy123456",
        "full_name": "Test Psychologist",
        "phone": "+79990000000",
        "access_until": (datetime.now(UTC) + timedelta(days=7)).isoformat(),
    }
    response = client.post(
        "/api/v1/admin/psychologists",
        json=payload,
        headers={"Authorization": f"Bearer {admin_token}"},
    )
    assert response.status_code == 200, response.text
    login = client.post("/api/v1/auth/login", json={"email": payload["email"], "password": payload["password"]})
    assert login.status_code == 200, login.text
    return login.json()["access_token"]


@pytest.fixture()
def sample_test_payload():
    return {
        "title": "Профориентационный тест",
        "description": "demo",
        "allow_client_report_email": True,
        "sections": [
            {
                "title": "Section 1",
                "description": "",
                "order_index": 0,
                "questions": [
                    {
                        "code": "q1",
                        "type": "single_choice",
                        "title": "Выберите",
                        "required": True,
                        "order_index": 0,
                        "settings": {},
                        "options": [
                            {"label": "A", "value": "a", "score_value": 2, "order_index": 0},
                            {"label": "B", "value": "b", "score_value": 1, "order_index": 1},
                        ],
                    }
                ],
            }
        ],
        "scoring_rules": [{"code": "metric1", "title": "Metric", "formula": "q1", "order_index": 0}],
    }
