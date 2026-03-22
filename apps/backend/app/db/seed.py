from datetime import UTC, datetime, timedelta

from app.core.security import get_password_hash
from app.db.session import SessionLocal
from app.models.enums import AccessStatus, QuestionType, UserRole
from app.models.psychologist_profile import PsychologistProfile
from app.models.question import Question
from app.models.question_option import QuestionOption
from app.models.scoring_rule import ScoringRule
from app.models.subscription import Subscription
from app.models.test import Test
from app.models.test_section import TestSection
from app.models.user import User


def run_seed():
    db = SessionLocal()
    try:
        if db.query(User).filter(User.email == "admin@example.com").first():
            print("Seed already applied")
            return

        admin = User(
            email="admin@example.com",
            password_hash=get_password_hash("admin12345"),
            full_name="Главный администратор",
            phone="+70000000000",
            role=UserRole.ADMIN,
        )
        psych = User(
            email="psy@example.com",
            password_hash=get_password_hash("psy12345"),
            full_name="Ирина Психолог",
            phone="+79991112233",
            role=UserRole.PSYCHOLOGIST,
        )
        db.add_all([admin, psych])
        db.flush()

        db.add(PsychologistProfile(user_id=psych.id, public_slug="irina-psychologist", bio_markdown="## Обо мне\nОпыт 10 лет", bio_html="<h2>Обо мне</h2><p>Опыт 10 лет</p>"))
        db.add(Subscription(psychologist_id=psych.id, status=AccessStatus.ACTIVE, access_until=datetime.now(UTC) + timedelta(days=30)))

        test = Test(psychologist_id=psych.id, title="Профориентация", description="Демо-тест", allow_client_report_email=True)
        db.add(test)
        db.flush()
        section = TestSection(test_id=test.id, title="Блок 1", description="Интересы", order_index=1)
        db.add(section)
        db.flush()
        q1 = Question(test_id=test.id, section_id=section.id, code="q1", type=QuestionType.SINGLE_CHOICE, title="Что нравится больше?", order_index=1)
        db.add(q1)
        db.flush()
        db.add_all([
            QuestionOption(question_id=q1.id, label="Анализировать", value="analysis", score_value=5, order_index=1),
            QuestionOption(question_id=q1.id, label="Общаться", value="social", score_value=3, order_index=2),
        ])
        q2 = Question(test_id=test.id, section_id=section.id, code="q2", type=QuestionType.RATING, title="Оцените интерес к математике", order_index=2)
        db.add(q2)
        db.add(ScoringRule(test_id=test.id, code="profile_score", title="Общий балл", formula="q1 + q2", order_index=1))
        db.commit()
        print("Seed applied")
    finally:
        db.close()


if __name__ == "__main__":
    run_seed()
