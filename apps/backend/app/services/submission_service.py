from datetime import UTC, datetime

from sqlalchemy.orm import Session, selectinload

from app.models.answer import Answer
from app.models.client_identity import ClientIdentity
from app.models.client_submission import ClientSubmission
from app.models.question import Question
from app.models.enums import SubmissionStatus, QuestionType
from app.models.scoring_rule import ScoringRule
from app.models.test import Test
from app.models.test_section import TestSection
from app.services.distribution_link_service import DistributionLinkService
from app.services.scoring_service import ScoringService
from app.services.versioning_service import VersioningService


class SubmissionService:
    def __init__(self, db: Session):
        self.db = db
        self.link_service = DistributionLinkService(db)
        self.scoring = ScoringService()
        self.versioning = VersioningService(db)

    def get_public_test(self, token: str):
        link = self.link_service.get_active_by_token(token)
        test = (
            self.db.query(Test)
            .options(selectinload(Test.sections).selectinload(TestSection.questions).selectinload(Question.options))
            .filter(Test.id == link.test_id, Test.is_deleted.is_(False))
            .first()
        )
        test.sections = sorted([s for s in test.sections if not s.is_deleted], key=lambda x: x.order_index)
        sections = []
        for section in test.sections:
            section.questions = sorted([q for q in section.questions if not q.is_deleted], key=lambda x: x.order_index)
            for q in section.questions:
                q.options = sorted([o for o in q.options if not o.is_deleted], key=lambda x: x.order_index)
            sections.append(
                {
                    "id": section.id,
                    "title": section.title,
                    "description": section.description,
                    "order_index": section.order_index,
                    "questions": [
                        {
                            "id": q.id,
                            "code": q.code,
                            "type": q.type,
                            "title": q.title,
                            "description": q.description,
                            "required": q.required,
                            "order_index": q.order_index,
                            "settings": q.settings,
                            "options": [
                                {
                                    "id": opt.id,
                                    "label": opt.label,
                                    "value": opt.value,
                                    "score_value": opt.score_value,
                                    "color_hex": opt.color_hex,
                                }
                                for opt in q.options
                            ],
                        }
                        for q in section.questions
                    ],
                }
            )
        return link, test, sections

    def _validate_client(self, intake_fields: dict, client_payload):
        fields = intake_fields.get("fields", [])
        for field in fields:
            code = field.get("code")
            required = field.get("required", False)
            if not required:
                continue
            if code in {"full_name", "email", "phone", "birth_date"}:
                value = getattr(client_payload, code, None)
            else:
                value = (client_payload.extra_fields or {}).get(code)
            if value in (None, "", []):
                raise ValueError(f"Required client field is missing: {code}")

    def _is_question_visible(self, question: Question, current_values: dict) -> bool:
        condition = (question.settings or {}).get("visible_if")
        if not condition:
            return True
        try:
            return self.scoring.eval_condition(condition, current_values)
        except Exception as exc:
            raise ValueError(f"Invalid branch condition for {question.code}: {exc}") from exc

    def submit_public(self, token: str, payload):
        link, test, _ = self.get_public_test(token)
        self._validate_client(test.intake_fields, payload.client)

        client = ClientIdentity(**payload.client.model_dump())
        self.db.add(client)
        self.db.flush()

        answer_values: dict[str, float | str | bool] = {}
        answer_snapshot = {}
        answers = []

        questions = (
            self.db.query(Question)
            .filter(Question.test_id == test.id, Question.is_deleted.is_(False))
            .options(selectinload(Question.options))
            .all()
        )
        questions = sorted(questions, key=lambda q: q.order_index)
        questions_by_id = {q.id: q for q in questions}
        answers_by_id = {a.question_id: a for a in payload.answers}

        visible_required_ids = set()
        for q in questions:
            if self._is_question_visible(q, answer_values):
                if q.required:
                    visible_required_ids.add(q.id)
                if q.id in answers_by_id:
                    normalized, score, raw_for_formula = self._normalize_and_score(q, answers_by_id[q.id].value)
                    answer_snapshot[q.code] = answers_by_id[q.id].value
                    answer_values[q.code] = raw_for_formula
                    answers.append(
                        Answer(
                            question_id=q.id,
                            question_code=q.code,
                            raw_value=answers_by_id[q.id].value,
                            normalized_value=normalized,
                            score_value=score,
                        )
                    )

        answered_ids = {a.question_id for a in payload.answers}
        missing_required = visible_required_ids - answered_ids
        if missing_required:
            missing_codes = [questions_by_id[qid].code for qid in missing_required]
            raise ValueError(f"Missing required answers: {', '.join(sorted(missing_codes))}")

        metrics = {}
        rules = self.db.query(ScoringRule).filter(ScoringRule.test_id == test.id).all()
        for rule in rules:
            metrics[rule.code] = self.scoring.eval_formula(rule.formula, answer_values)

        required_count = len(visible_required_ids) or 1
        answered_required = len([a for a in payload.answers if a.question_id in visible_required_ids])
        progress = min(100, int(answered_required / required_count * 100))

        submission = ClientSubmission(
            test_id=test.id,
            link_id=link.id,
            client_identity_id=client.id,
            started_at=datetime.now(UTC),
            submitted_at=datetime.now(UTC),
            progress_percent=progress,
            status=SubmissionStatus.SUBMITTED,
            answers_snapshot=answer_snapshot,
            metrics_snapshot=metrics,
            snapshot_test_version_json={
                "version": test.current_version,
                "test": self.versioning.build_snapshot(test),
            },
        )
        self.db.add(submission)
        self.db.flush()
        for answer in answers:
            answer.submission_id = submission.id
            self.db.add(answer)

        link.current_uses += 1
        self.db.commit()
        return self.get_submission_by_id(submission.id)

    def _normalize_and_score(self, question: Question, value: dict) -> tuple[str | None, float, float | str | bool]:
        qtype = question.type.value if hasattr(question.type, 'value') else str(question.type)
        if qtype in {QuestionType.TEXT.value, QuestionType.TEXTAREA.value, QuestionType.DATETIME.value}:
            text = str(value.get("value", ""))
            return text, 0.0, text
        if qtype in {QuestionType.NUMBER.value, QuestionType.SLIDER.value, QuestionType.RATING.value}:
            numeric = float(value.get("value", 0))
            return str(numeric), numeric, numeric
        if qtype == QuestionType.BOOLEAN.value:
            v = bool(value.get("value", False))
            return str(v).lower(), 1.0 if v else 0.0, v
        if qtype == QuestionType.SINGLE_CHOICE.value:
            selected = str(value.get("value", ""))
            option = next((o for o in question.options if o.value == selected), None)
            score = float(option.score_value if option else 0.0)
            return selected, score, score
        if qtype == QuestionType.MULTIPLE_CHOICE.value:
            selected_list = value.get("value", [])
            total = 0.0
            for selected in selected_list:
                option = next((o for o in question.options if o.value == selected), None)
                total += float(option.score_value if option else 0.0)
            return ",".join(map(str, selected_list)), total, total
        if qtype == QuestionType.COLOR_RANK.value:
            ordered = value.get("value", [])
            total = 0.0
            for idx, selected in enumerate(ordered):
                option = next((o for o in question.options if o.value == selected), None)
                if option:
                    total += max(0.0, option.score_value - idx)
            return ",".join(map(str, ordered)), total, total
        return None, 0.0, 0.0

    def list_submissions(self, psychologist_id: str, test_id: str, link_id: str | None = None, full_name: str | None = None, email: str | None = None, phone: str | None = None):
        query = (
            self.db.query(ClientSubmission)
            .join(Test, Test.id == ClientSubmission.test_id)
            .join(ClientIdentity, ClientIdentity.id == ClientSubmission.client_identity_id)
            .options(selectinload(ClientSubmission.client_identity))
            .filter(Test.psychologist_id == psychologist_id, Test.id == test_id, Test.is_deleted.is_(False))
            .order_by(ClientSubmission.submitted_at.desc())
        )
        if link_id:
            query = query.filter(ClientSubmission.link_id == link_id)
        if full_name:
            query = query.filter(ClientIdentity.full_name.ilike(f"%{full_name}%"))
        if email:
            query = query.filter(ClientIdentity.email.ilike(f"%{email}%"))
        if phone:
            query = query.filter(ClientIdentity.phone.ilike(f"%{phone}%"))
        return query.all()

    def get_submission(self, psychologist_id: str, submission_id: str):
        submission = (
            self.db.query(ClientSubmission)
            .join(Test, Test.id == ClientSubmission.test_id)
            .options(selectinload(ClientSubmission.client_identity), selectinload(ClientSubmission.answers))
            .filter(Test.psychologist_id == psychologist_id, Test.is_deleted.is_(False), ClientSubmission.id == submission_id)
            .first()
        )
        if not submission:
            raise ValueError("Submission not found")
        return submission

    def get_submission_by_id(self, submission_id: str):
        submission = (
            self.db.query(ClientSubmission)
            .options(selectinload(ClientSubmission.client_identity), selectinload(ClientSubmission.answers))
            .filter(ClientSubmission.id == submission_id)
            .first()
        )
        if not submission:
            raise ValueError("Submission not found")
        return submission
