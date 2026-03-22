from datetime import UTC, datetime

from sqlalchemy.orm import Session, selectinload

from app.models.enums import QuestionType
from app.models.question import Question
from app.models.question_option import QuestionOption
from app.models.test import Test
from app.models.test_section import TestSection
from app.services.versioning_service import VersioningService


class BuilderService:
    def __init__(self, db: Session):
        self.db = db
        self.versioning = VersioningService(db)

    def _get_test(self, psychologist_id: str, test_id: str) -> Test:
        test = self.db.query(Test).filter(Test.id == test_id, Test.psychologist_id == psychologist_id, Test.is_deleted.is_(False)).first()
        if not test:
            raise ValueError("Test not found")
        return test

    def _bump_version(self, test: Test):
        test.current_version += 1
        self.versioning.create_version(test)

    def _get_section(self, psychologist_id: str, test_id: str, section_id: str) -> TestSection:
        self._get_test(psychologist_id, test_id)
        section = self.db.query(TestSection).filter(TestSection.id == section_id, TestSection.test_id == test_id, TestSection.is_deleted.is_(False)).first()
        if not section:
            raise ValueError("Section not found")
        return section

    def _get_question(self, psychologist_id: str, test_id: str, question_id: str) -> Question:
        self._get_test(psychologist_id, test_id)
        question = (
            self.db.query(Question)
            .options(selectinload(Question.options))
            .filter(Question.id == question_id, Question.test_id == test_id, Question.is_deleted.is_(False))
            .first()
        )
        if not question:
            raise ValueError("Question not found")
        return question

    def _get_option(self, psychologist_id: str, test_id: str, option_id: str) -> QuestionOption:
        self._get_test(psychologist_id, test_id)
        option = (
            self.db.query(QuestionOption)
            .join(Question, Question.id == QuestionOption.question_id)
            .filter(QuestionOption.id == option_id, Question.test_id == test_id, QuestionOption.is_deleted.is_(False))
            .first()
        )
        if not option:
            raise ValueError("Option not found")
        return option

    def _ensure_question_code_unique(self, test_id: str, code: str, ignore_question_id: str | None = None):
        q = self.db.query(Question).filter(Question.test_id == test_id, Question.code == code, Question.is_deleted.is_(False))
        if ignore_question_id:
            q = q.filter(Question.id != ignore_question_id)
        if q.first():
            raise ValueError(f"Duplicate question code: {code}")

    def create_section(self, psychologist_id: str, test_id: str, payload):
        test = self._get_test(psychologist_id, test_id)
        section = TestSection(test_id=test_id, **payload.model_dump())
        self.db.add(section)
        self.db.flush()
        self._bump_version(test)
        self.db.commit()
        self.db.refresh(section)
        return section

    def update_section(self, psychologist_id: str, test_id: str, section_id: str, payload):
        test = self._get_test(psychologist_id, test_id)
        section = self._get_section(psychologist_id, test_id, section_id)
        for field, value in payload.model_dump(exclude_unset=True).items():
            setattr(section, field, value)
        self._bump_version(test)
        self.db.commit()
        self.db.refresh(section)
        return section

    def delete_section(self, psychologist_id: str, test_id: str, section_id: str):
        test = self._get_test(psychologist_id, test_id)
        section = self._get_section(psychologist_id, test_id, section_id)
        section.is_deleted = True
        section.deleted_at = datetime.now(UTC)
        self._bump_version(test)
        self.db.commit()

    def create_question(self, psychologist_id: str, test_id: str, section_id: str, payload):
        test = self._get_test(psychologist_id, test_id)
        self._get_section(psychologist_id, test_id, section_id)
        self._ensure_question_code_unique(test_id, payload.code)
        if payload.type in {QuestionType.SINGLE_CHOICE, QuestionType.MULTIPLE_CHOICE, QuestionType.COLOR_RANK} and not payload.options:
            raise ValueError(f"Question {payload.code} must contain options")
        question = Question(
            test_id=test_id,
            section_id=section_id,
            code=payload.code,
            type=payload.type,
            title=payload.title,
            description=payload.description,
            required=payload.required,
            order_index=payload.order_index,
            settings=payload.settings,
        )
        self.db.add(question)
        self.db.flush()
        for option in payload.options:
            self.db.add(QuestionOption(question_id=question.id, **option.model_dump()))
        self._bump_version(test)
        self.db.commit()
        return self._get_question(psychologist_id, test_id, question.id)

    def update_question(self, psychologist_id: str, test_id: str, question_id: str, payload):
        test = self._get_test(psychologist_id, test_id)
        question = self._get_question(psychologist_id, test_id, question_id)
        data = payload.model_dump(exclude_unset=True)
        if "code" in data:
            self._ensure_question_code_unique(test_id, data["code"], ignore_question_id=question.id)
        for field, value in data.items():
            setattr(question, field, value)
        self._bump_version(test)
        self.db.commit()
        return self._get_question(psychologist_id, test_id, question.id)

    def delete_question(self, psychologist_id: str, test_id: str, question_id: str):
        test = self._get_test(psychologist_id, test_id)
        question = self._get_question(psychologist_id, test_id, question_id)
        question.is_deleted = True
        question.deleted_at = datetime.now(UTC)
        self._bump_version(test)
        self.db.commit()

    def create_option(self, psychologist_id: str, test_id: str, question_id: str, payload):
        test = self._get_test(psychologist_id, test_id)
        question = self._get_question(psychologist_id, test_id, question_id)
        option = QuestionOption(question_id=question.id, **payload.model_dump())
        self.db.add(option)
        self.db.flush()
        self._bump_version(test)
        self.db.commit()
        self.db.refresh(option)
        return option

    def update_option(self, psychologist_id: str, test_id: str, option_id: str, payload):
        test = self._get_test(psychologist_id, test_id)
        option = self._get_option(psychologist_id, test_id, option_id)
        for field, value in payload.model_dump(exclude_unset=True).items():
            setattr(option, field, value)
        self._bump_version(test)
        self.db.commit()
        self.db.refresh(option)
        return option

    def delete_option(self, psychologist_id: str, test_id: str, option_id: str):
        test = self._get_test(psychologist_id, test_id)
        option = self._get_option(psychologist_id, test_id, option_id)
        option.is_deleted = True
        option.deleted_at = datetime.now(UTC)
        self._bump_version(test)
        self.db.commit()
