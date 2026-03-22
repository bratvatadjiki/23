from copy import deepcopy

from sqlalchemy.orm import Session, selectinload

from app.models.question import Question
from app.models.scoring_rule import ScoringRule
from app.models.test import Test
from app.models.test_section import TestSection
from app.models.test_version import TestVersion


class VersioningService:
    def __init__(self, db: Session):
        self.db = db

    def build_snapshot(self, test: Test) -> dict:
        test = (
            self.db.query(Test)
            .options(
                selectinload(Test.sections).selectinload(TestSection.questions).selectinload(Question.options),
                selectinload(Test.scoring_rules),
            )
            .filter(Test.id == test.id)
            .first()
        )
        sections = []
        for section in sorted([s for s in test.sections if not s.is_deleted], key=lambda s: s.order_index):
            questions = []
            for q in sorted([q for q in section.questions if not q.is_deleted], key=lambda x: x.order_index):
                questions.append({
                    "code": q.code,
                    "type": q.type.value if hasattr(q.type, "value") else str(q.type),
                    "title": q.title,
                    "description": q.description,
                    "required": q.required,
                    "order_index": q.order_index,
                    "settings": deepcopy(q.settings or {}),
                    "options": [
                        {
                            "label": opt.label,
                            "value": opt.value,
                            "score_value": opt.score_value,
                            "color_hex": opt.color_hex,
                            "order_index": opt.order_index,
                        }
                        for opt in sorted([o for o in q.options if not o.is_deleted], key=lambda o: o.order_index)
                    ],
                })
            sections.append({
                "title": section.title,
                "description": section.description,
                "order_index": section.order_index,
                "questions": questions,
            })
        return {
            "title": test.title,
            "description": test.description,
            "status": test.status.value if hasattr(test.status, "value") else str(test.status),
            "allow_client_report_email": test.allow_client_report_email,
            "current_version": test.current_version,
            "intake_fields": deepcopy(test.intake_fields or {}),
            "sections": sections,
            "scoring_rules": [
                {
                    "code": rule.code,
                    "title": rule.title,
                    "formula": rule.formula,
                    "interpretation": deepcopy(rule.interpretation or {}),
                    "order_index": rule.order_index,
                }
                for rule in sorted(test.scoring_rules, key=lambda r: r.order_index)
            ],
        }

    def create_version(self, test: Test) -> TestVersion:
        snapshot = self.build_snapshot(test)
        version = TestVersion(test_id=test.id, version_number=test.current_version, snapshot=snapshot)
        self.db.add(version)
        return version
