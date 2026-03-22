import re
from copy import deepcopy
from datetime import UTC, datetime

from sqlalchemy.orm import Session, selectinload

from app.models.enums import QuestionType, TestStatus
from app.models.question import Question
from app.models.question_option import QuestionOption
from app.models.scoring_rule import ScoringRule
from app.models.test import Test
from app.models.test_section import TestSection
from app.services.report_template_service import ReportTemplateService
from app.services.versioning_service import VersioningService


class TestService:
    def __init__(self, db: Session):
        self.db = db
        self.report_template_service = ReportTemplateService(db)
        self.versioning = VersioningService(db)

    def _default_intake_fields(self):
        return {
            "fields": [
                {"code": "full_name", "label": "ФИО", "type": "text", "required": True, "system": True},
                {"code": "email", "label": "E-mail", "type": "email", "required": True, "system": True},
                {"code": "phone", "label": "Телефон", "type": "text", "required": True, "system": True},
            ]
        }

    def _validate_intake_fields(self, intake_fields: dict | None):
        data = deepcopy(intake_fields or self._default_intake_fields())
        fields = data.get("fields", [])
        if not isinstance(fields, list) or not fields:
            raise ValueError("intake_fields.fields must be a non-empty list")
        codes = set()
        has_full_name = False
        for field in fields:
            code = field.get("code")
            if not code:
                raise ValueError("Each intake field must have code")
            if code in codes:
                raise ValueError(f"Duplicate intake field code: {code}")
            codes.add(code)
            if code == "full_name":
                has_full_name = True
                field["required"] = True
                field["system"] = True
        if not has_full_name:
            raise ValueError("Field full_name is required")
        return data

    def _validate_questions_and_rules(self, payload):
        question_codes = []
        for section in payload.sections:
            for q in section.questions:
                if q.code in question_codes:
                    raise ValueError(f"Duplicate question code: {q.code}")
                question_codes.append(q.code)
                if q.type in {QuestionType.SINGLE_CHOICE, QuestionType.MULTIPLE_CHOICE, QuestionType.COLOR_RANK} and not q.options:
                    raise ValueError(f"Question {q.code} must contain options")
        for rule in payload.scoring_rules:
            referenced = set(re.findall(r"[A-Za-z_][A-Za-z0-9_]*", rule.formula))
            reserved = {"sum", "avg", "min", "max", "count", "abs", "round", "if", "if_", "count_if", "exists", "sqrt", "and", "or", "not", "True", "False"}
            bad = [token for token in referenced if token not in reserved and token not in question_codes]
            if bad:
                raise ValueError(f"Scoring rule {rule.code} uses unknown question codes: {', '.join(sorted(set(bad)))}")

    def _base_query(self, psychologist_id: str):
        return self.db.query(Test).filter(Test.psychologist_id == psychologist_id)

    def _touch_version(self, test: Test):
        test.current_version += 1
        self.versioning.create_version(test)

    def create_test(self, psychologist_id: str, payload):
        intake_fields = self._validate_intake_fields(payload.intake_fields)
        self._validate_questions_and_rules(payload)

        test = Test(
            psychologist_id=psychologist_id,
            title=payload.title,
            description=payload.description,
            allow_client_report_email=payload.allow_client_report_email,
            intake_fields=intake_fields,
        )
        self.db.add(test)
        self.db.flush()

        for section_in in payload.sections:
            section = TestSection(
                test_id=test.id,
                title=section_in.title,
                description=section_in.description,
                order_index=section_in.order_index,
            )
            self.db.add(section)
            self.db.flush()
            for q_in in section_in.questions:
                question = Question(
                    test_id=test.id,
                    section_id=section.id,
                    code=q_in.code,
                    type=q_in.type,
                    title=q_in.title,
                    description=q_in.description,
                    required=q_in.required,
                    order_index=q_in.order_index,
                    settings=q_in.settings,
                )
                self.db.add(question)
                self.db.flush()
                for opt_in in q_in.options:
                    self.db.add(QuestionOption(question_id=question.id, **opt_in.model_dump()))

        for rule in payload.scoring_rules:
            self.db.add(ScoringRule(test_id=test.id, **rule.model_dump()))

        self.report_template_service.ensure_defaults_for_test(test.id)
        self.versioning.create_version(test)
        self.db.commit()
        return self.get_detail(test.id, psychologist_id)

    def get_list(self, psychologist_id: str, include_deleted: bool = False):
        query = self._base_query(psychologist_id)
        if not include_deleted:
            query = query.filter(Test.is_deleted.is_(False))
        return query.order_by(Test.created_at.desc()).all()

    def get_detail(self, test_id: str, psychologist_id: str) -> Test:
        test = (
            self.db.query(Test)
            .options(
                selectinload(Test.sections).selectinload(TestSection.questions).selectinload(Question.options),
                selectinload(Test.scoring_rules),
                selectinload(Test.versions),
            )
            .filter(Test.id == test_id, Test.psychologist_id == psychologist_id)
            .first()
        )
        if not test or test.is_deleted:
            raise ValueError("Test not found")
        test.sections = sorted([s for s in test.sections if not s.is_deleted], key=lambda x: x.order_index)
        for section in test.sections:
            section.questions = sorted([q for q in section.questions if not q.is_deleted], key=lambda x: x.order_index)
            for question in section.questions:
                question.options = sorted([o for o in question.options if not o.is_deleted], key=lambda x: x.order_index)
        test.scoring_rules.sort(key=lambda x: x.order_index)
        test.report_templates = self.report_template_service.list_templates(psychologist_id, test.id)
        test.versions = sorted(test.versions, key=lambda x: x.version_number, reverse=True)
        return test

    def get_test_for_write(self, test_id: str, psychologist_id: str) -> Test:
        test = self.db.query(Test).filter(Test.id == test_id, Test.psychologist_id == psychologist_id).first()
        if not test or test.is_deleted:
            raise ValueError("Test not found")
        return test

    def update_test(self, test_id: str, psychologist_id: str, payload):
        test = self.get_test_for_write(test_id, psychologist_id)
        data = payload.model_dump(exclude_none=True)
        if "intake_fields" in data:
            data["intake_fields"] = self._validate_intake_fields(data["intake_fields"])
        for field, value in data.items():
            setattr(test, field, value)
        self._touch_version(test)
        self.db.commit()
        return self.get_detail(test_id, psychologist_id)

    def clone_test(self, test_id: str, psychologist_id: str, title: str | None = None):
        source = self.get_detail(test_id, psychologist_id)
        clone = Test(
            psychologist_id=psychologist_id,
            title=title or f"{source.title} (копия)",
            description=source.description,
            allow_client_report_email=source.allow_client_report_email,
            intake_fields=deepcopy(source.intake_fields),
        )
        self.db.add(clone)
        self.db.flush()
        for section in source.sections:
            new_section = TestSection(
                test_id=clone.id,
                title=section.title,
                description=section.description,
                order_index=section.order_index,
            )
            self.db.add(new_section)
            self.db.flush()
            for q in section.questions:
                new_q = Question(
                    test_id=clone.id,
                    section_id=new_section.id,
                    code=q.code,
                    type=q.type,
                    title=q.title,
                    description=q.description,
                    required=q.required,
                    order_index=q.order_index,
                    settings=deepcopy(q.settings or {}),
                )
                self.db.add(new_q)
                self.db.flush()
                for opt in q.options:
                    self.db.add(QuestionOption(
                        question_id=new_q.id,
                        label=opt.label,
                        value=opt.value,
                        score_value=opt.score_value,
                        color_hex=opt.color_hex,
                        order_index=opt.order_index,
                    ))
        for rule in source.scoring_rules:
            self.db.add(ScoringRule(
                test_id=clone.id,
                code=rule.code,
                title=rule.title,
                formula=rule.formula,
                interpretation=rule.interpretation,
                order_index=rule.order_index,
            ))
        self.report_template_service.ensure_defaults_for_test(clone.id)
        self.versioning.create_version(clone)
        self.db.commit()
        return self.get_detail(clone.id, psychologist_id)

    def soft_delete(self, test_id: str, psychologist_id: str):
        test = self.get_test_for_write(test_id, psychologist_id)
        test.is_deleted = True
        test.deleted_at = datetime.now(UTC)
        self.db.commit()

    def restore(self, test_id: str, psychologist_id: str):
        test = self.db.query(Test).filter(Test.id == test_id, Test.psychologist_id == psychologist_id).first()
        if not test:
            raise ValueError("Test not found")
        test.is_deleted = False
        test.deleted_at = None
        self.db.commit()
        return self.get_detail(test_id, psychologist_id)

    def bulk_action(self, psychologist_id: str, payload):
        action = payload.action.lower()
        changed = 0
        for test in self._base_query(psychologist_id).filter(Test.id.in_(payload.test_ids)).all():
            if action == "archive":
                test.status = TestStatus.ARCHIVED
                changed += 1
            elif action == "publish":
                test.status = TestStatus.PUBLISHED
                changed += 1
            elif action == "delete":
                if not test.is_deleted:
                    test.is_deleted = True
                    test.deleted_at = datetime.now(UTC)
                    changed += 1
            elif action == "restore":
                if test.is_deleted:
                    test.is_deleted = False
                    test.deleted_at = None
                    changed += 1
            else:
                raise ValueError("Unsupported bulk action")
        self.db.commit()
        return {"changed": changed, "action": action}

    def list_versions(self, test_id: str, psychologist_id: str):
        test = self.get_test_for_write(test_id, psychologist_id)
        return sorted(test.versions, key=lambda x: x.version_number, reverse=True)
