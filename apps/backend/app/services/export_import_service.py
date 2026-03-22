from __future__ import annotations

from types import SimpleNamespace
from typing import Any
from uuid import UUID

from sqlalchemy.orm import Session

from app.models.question import Question
from app.models.question_option import QuestionOption
from app.models.report_template import ReportTemplate
from app.models.scoring_rule import ScoringRule
from app.models.test import Test
from app.models.test_section import TestSection
from app.services.report_template_service import ReportTemplateService


class ExportImportService:
    def __init__(self, db: Session) -> None:
        self.db = db
        self.report_template_service = ReportTemplateService(db)

    def _as_dict(self, value: Any) -> dict[str, Any]:
        if value is None:
            return {}

        if isinstance(value, dict):
            return value

        if hasattr(value, "model_dump"):
            return value.model_dump()

        if hasattr(value, "__dict__"):
            return {
                key: item
                for key, item in vars(value).items()
                if not key.startswith("_")
            }

        raise ValueError("Object cannot be converted to dict")

    def _as_list(self, value: Any) -> list[Any]:
        if value is None:
            return []
        if isinstance(value, list):
            return value
        return list(value)

    def export_test(self, psychologist_id: str | UUID, test_id: str | UUID) -> dict[str, Any]:
        test = (
            self.db.query(Test)
            .filter(
                Test.id == str(test_id),
                Test.psychologist_id == str(psychologist_id),
            )
            .first()
        )
        if not test:
            raise ValueError("Test not found")

        sections_payload: list[dict[str, Any]] = []
        sections = sorted(
            [section for section in test.sections if not getattr(section, "is_deleted", False)],
            key=lambda item: item.order_index,
        )

        for section in sections:
            questions_payload: list[dict[str, Any]] = []
            questions = sorted(
                [question for question in section.questions if not getattr(question, "is_deleted", False)],
                key=lambda item: item.order_index,
            )

            for question in questions:
                options_payload = []
                options = sorted(
                    [option for option in question.options if not getattr(option, "is_deleted", False)],
                    key=lambda item: item.order_index,
                )
                for option in options:
                    options_payload.append(
                        {
                            "label": option.label,
                            "value": option.value,
                            "score_value": option.score_value,
                            "color_hex": option.color_hex,
                            "order_index": option.order_index,
                        }
                    )

                questions_payload.append(
                    {
                        "code": question.code,
                        "type": question.type,
                        "title": question.title,
                        "description": question.description,
                        "required": question.required,
                        "order_index": question.order_index,
                        "settings": question.settings or {},
                        "options": options_payload,
                    }
                )

            sections_payload.append(
                {
                    "title": section.title,
                    "description": section.description,
                    "order_index": section.order_index,
                    "questions": questions_payload,
                }
            )

        scoring_rules_payload = []
        scoring_rules = sorted(test.scoring_rules, key=lambda item: item.order_index)
        for rule in scoring_rules:
            scoring_rules_payload.append(
                {
                    "code": rule.code,
                    "title": rule.title,
                    "formula": rule.formula,
                    "interpretation": rule.interpretation,
                    "order_index": rule.order_index,
                }
            )

        report_templates_payload = []
        templates = (
            self.db.query(ReportTemplate)
            .filter(ReportTemplate.test_id == str(test.id))
            .order_by(ReportTemplate.audience.asc(), ReportTemplate.created_at.asc())
            .all()
        )
        for template in templates:
            report_templates_payload.append(
                {
                    "audience": template.audience,
                    "title": template.title,
                    "description": template.description,
                    "is_default": template.is_default,
                    "layout": template.layout or [],
                }
            )

        return {
            "data": {
                "meta": {
                    "title": test.title,
                    "description": test.description,
                    "allow_client_report_email": test.allow_client_report_email,
                    "status": test.status,
                },
                "intake_fields": test.intake_fields or {"fields": []},
                "sections": sections_payload,
                "scoring_rules": scoring_rules_payload,
                "report_templates": report_templates_payload,
            }
        }

    def import_test(self, psychologist_id: str | UUID, payload_data: Any) -> dict[str, Any]:
        data = self._as_dict(payload_data)
        meta = self._as_dict(data.get("meta"))
        intake_fields = data.get("intake_fields") or {"fields": []}
        sections = self._as_list(data.get("sections"))
        scoring_rules = self._as_list(data.get("scoring_rules"))
        report_templates = self._as_list(data.get("report_templates"))

        created = Test(
            psychologist_id=str(psychologist_id),
            title=meta.get("title", "Импортированный тест"),
            description=meta.get("description"),
            status=meta.get("status", "draft"),
            allow_client_report_email=bool(meta.get("allow_client_report_email", False)),
            intake_fields=intake_fields,
            current_version=1,
            is_deleted=False,
        )
        self.db.add(created)
        self.db.flush()

        created_section_titles: list[str] = []
        created_rule_codes: list[str] = []

        for section_data_raw in sections:
            section_data = self._as_dict(section_data_raw)
            section = TestSection(
                test_id=str(created.id),
                title=section_data.get("title"),
                description=section_data.get("description"),
                order_index=int(section_data.get("order_index", 0)),
                is_deleted=False,
            )
            self.db.add(section)
            self.db.flush()
            created_section_titles.append(section.title)

            for question_data_raw in self._as_list(section_data.get("questions")):
                question_data = self._as_dict(question_data_raw)

                question = Question(
                    test_id=str(created.id),
                    section_id=str(section.id),
                    code=question_data.get("code"),
                    type=question_data.get("type"),
                    title=question_data.get("title"),
                    description=question_data.get("description"),
                    required=bool(question_data.get("required", False)),
                    order_index=int(question_data.get("order_index", 0)),
                    settings=question_data.get("settings", {}) or {},
                    is_deleted=False,
                )
                self.db.add(question)
                self.db.flush()

                for option_data_raw in self._as_list(question_data.get("options")):
                    option_data = self._as_dict(option_data_raw)
                    option = QuestionOption(
                        question_id=str(question.id),
                        label=option_data.get("label"),
                        value=option_data.get("value"),
                        score_value=option_data.get("score_value"),
                        color_hex=option_data.get("color_hex"),
                        order_index=int(option_data.get("order_index", 0)),
                        is_deleted=False,
                    )
                    self.db.add(option)

        for rule_data_raw in scoring_rules:
            rule_data = self._as_dict(rule_data_raw)
            rule = ScoringRule(
                test_id=str(created.id),
                code=rule_data.get("code"),
                title=rule_data.get("title"),
                formula=rule_data.get("formula"),
                interpretation=rule_data.get("interpretation"),
                order_index=int(rule_data.get("order_index", 0)),
            )
            self.db.add(rule)
            created_rule_codes.append(rule.code)

        self.db.flush()

        # Импорт шаблонов отчётов
        # Теперь работает и с dict, и с объектами.
        if report_templates:
            for template_raw in report_templates:
                template_data = self._as_dict(template_raw)
                self.report_template_service.create_template(
                    psychologist_id,
                    created.id,
                    SimpleNamespace(
                        audience=template_data.get("audience"),
                        title=template_data.get("title"),
                        description=template_data.get("description", ""),
                        is_default=bool(template_data.get("is_default", False)),
                        layout=template_data.get("layout", []),
                    ),
                )
        else:
            self.report_template_service.ensure_default_templates(psychologist_id, created.id)

        self.db.flush()
        self.db.refresh(created)

        # Возвращаем только сериализуемые примитивы под TestImportOut
        return {
            "id": str(created.id),
            "psychologist_id": str(created.psychologist_id),
            "title": created.title,
            "description": created.description,
            "status": created.status,
            "allow_client_report_email": created.allow_client_report_email,
            "intake_fields": created.intake_fields or {"fields": []},
            "sections": created_section_titles,
            "scoring_rules": created_rule_codes,
        }