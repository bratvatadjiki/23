from __future__ import annotations

from collections.abc import Mapping
from types import SimpleNamespace
from typing import Any
from uuid import UUID

from sqlalchemy.orm import Session

from app.models.report_template import ReportTemplate


class ReportTemplateService:
    def __init__(self, db: Session) -> None:
        self.db = db

    def _as_dict(self, value: Any) -> dict[str, Any]:
        if value is None:
            return {}

        if isinstance(value, dict):
            return value

        if hasattr(value, "model_dump"):
            return value.model_dump()

        if isinstance(value, Mapping):
            return dict(value)

        if hasattr(value, "__dict__"):
            return {
                key: item
                for key, item in vars(value).items()
                if not key.startswith("_")
            }

        raise ValueError("Object cannot be converted to dict")

    def _ensure_list(self, value: Any) -> list[Any]:
        if value is None:
            return []
        if isinstance(value, list):
            return value
        return list(value)

    def _normalize_layout_block(self, block: Any) -> dict[str, Any]:
        if hasattr(block, "model_dump"):
            block = block.model_dump()
        elif isinstance(block, Mapping):
            block = dict(block)
        elif hasattr(block, "__dict__"):
            block = {
                key: value
                for key, value in vars(block).items()
                if not key.startswith("_")
            }

        if not isinstance(block, dict):
            raise ValueError("Each layout block must be a dictionary-like object")

        normalized = {
            "type": block.get("type"),
            "config": block.get("config", {}) or {},
            "order_index": int(block.get("order_index", 0)),
        }

        if not normalized["type"]:
            raise ValueError("Each layout block must contain 'type'")

        if not isinstance(normalized["config"], dict):
            raise ValueError("Layout block config must be an object")

        return normalized

    def _validate_layout(self, layout: Any) -> list[dict[str, Any]]:
        raw_items = self._ensure_list(layout)
        normalized_layout: list[dict[str, Any]] = []

        for block in raw_items:
            normalized_layout.append(self._normalize_layout_block(block))

        normalized_layout.sort(key=lambda item: item.get("order_index", 0))
        return normalized_layout

    def _payload_field(self, payload: Any, field_name: str, default: Any = None) -> Any:
        if payload is None:
            return default

        if isinstance(payload, dict):
            return payload.get(field_name, default)

        return getattr(payload, field_name, default)

    def list_templates(self, psychologist_id: str | UUID, test_id: str | UUID) -> list[ReportTemplate]:
        return (
            self.db.query(ReportTemplate)
            .filter(
                ReportTemplate.test_id == str(test_id),
            )
            .order_by(ReportTemplate.audience.asc(), ReportTemplate.created_at.asc())
            .all()
        )

    def get_template(
        self,
        psychologist_id: str | UUID,
        test_id: str | UUID,
        template_id: str | UUID,
    ) -> ReportTemplate:
        template = (
            self.db.query(ReportTemplate)
            .filter(
                ReportTemplate.id == str(template_id),
                ReportTemplate.test_id == str(test_id),
            )
            .first()
        )
        if not template:
            raise ValueError("Report template not found")
        return template

    def create_template(
        self,
        psychologist_id: str | UUID,
        test_id: str | UUID,
        payload: Any,
    ) -> ReportTemplate:
        audience = self._payload_field(payload, "audience")
        title = self._payload_field(payload, "title")
        description = self._payload_field(payload, "description", "")
        is_default = bool(self._payload_field(payload, "is_default", False))
        layout = self._validate_layout(self._payload_field(payload, "layout", []))

        if not audience:
            raise ValueError("Template audience is required")
        if not title:
            raise ValueError("Template title is required")

        template = ReportTemplate(
            test_id=str(test_id),
            audience=audience,
            title=title,
            description=description,
            is_default=is_default,
            layout=layout,
        )

        if is_default:
            (
                self.db.query(ReportTemplate)
                .filter(
                    ReportTemplate.test_id == str(test_id),
                    ReportTemplate.audience == audience,
                    ReportTemplate.is_default.is_(True),
                )
                .update({"is_default": False}, synchronize_session=False)
            )

        self.db.add(template)
        self.db.flush()
        self.db.refresh(template)
        return template

    def update_template(
        self,
        psychologist_id: str | UUID,
        test_id: str | UUID,
        template_id: str | UUID,
        payload: Any,
    ) -> ReportTemplate:
        template = self.get_template(psychologist_id, test_id, template_id)

        if self._payload_field(payload, "audience", None) is not None:
            template.audience = self._payload_field(payload, "audience")

        if self._payload_field(payload, "title", None) is not None:
            template.title = self._payload_field(payload, "title")

        if self._payload_field(payload, "description", None) is not None:
            template.description = self._payload_field(payload, "description") or ""

        if self._payload_field(payload, "layout", None) is not None:
            template.layout = self._validate_layout(self._payload_field(payload, "layout"))

        if self._payload_field(payload, "is_default", None) is not None:
            new_is_default = bool(self._payload_field(payload, "is_default"))
            if new_is_default:
                (
                    self.db.query(ReportTemplate)
                    .filter(
                        ReportTemplate.test_id == str(test_id),
                        ReportTemplate.audience == template.audience,
                        ReportTemplate.is_default.is_(True),
                        ReportTemplate.id != str(template_id),
                    )
                    .update({"is_default": False}, synchronize_session=False)
                )
            template.is_default = new_is_default

        self.db.add(template)
        self.db.flush()
        self.db.refresh(template)
        return template

    def delete_template(
        self,
        psychologist_id: str | UUID,
        test_id: str | UUID,
        template_id: str | UUID,
    ) -> None:
        template = self.get_template(psychologist_id, test_id, template_id)
        self.db.delete(template)
        self.db.flush()

    def get_default_template(
        self,
        test_id: str | UUID,
        audience: str,
    ) -> ReportTemplate | None:
        return (
            self.db.query(ReportTemplate)
            .filter(
                ReportTemplate.test_id == str(test_id),
                ReportTemplate.audience == audience,
                ReportTemplate.is_default.is_(True),
            )
            .first()
        )

    def ensure_default_templates(
        self,
        psychologist_id: str | UUID,
        test_id: str | UUID,
    ) -> list[ReportTemplate]:
        created: list[ReportTemplate] = []

        client_default = self.get_default_template(test_id, "client")
        if not client_default:
            created.append(
                self.create_template(
                    psychologist_id,
                    test_id,
                    SimpleNamespace(
                        audience="client",
                        title="Клиентский шаблон",
                        description="Создан автоматически",
                        is_default=True,
                        layout=[
                            {
                                "type": "title",
                                "config": {"text": "Результаты тестирования"},
                                "order_index": 0,
                            },
                            {
                                "type": "client_info",
                                "config": {},
                                "order_index": 10,
                            },
                            {
                                "type": "metrics_table",
                                "config": {"show_descriptions": True},
                                "order_index": 20,
                            },
                            {
                                "type": "chart",
                                "config": {"metric_codes": []},
                                "order_index": 30,
                            },
                            {
                                "type": "interpretation",
                                "config": {"metric_codes": []},
                                "order_index": 40,
                            },
                        ],
                    ),
                )
            )

        psychologist_default = self.get_default_template(test_id, "psychologist")
        if not psychologist_default:
            created.append(
                self.create_template(
                    psychologist_id,
                    test_id,
                    SimpleNamespace(
                        audience="psychologist",
                        title="Технический шаблон",
                        description="Создан автоматически",
                        is_default=True,
                        layout=[
                            {
                                "type": "title",
                                "config": {"text": "Технический отчёт"},
                                "order_index": 0,
                            },
                            {
                                "type": "client_info",
                                "config": {},
                                "order_index": 10,
                            },
                            {
                                "type": "metrics_table",
                                "config": {"show_descriptions": False},
                                "order_index": 20,
                            },
                            {
                                "type": "answers_table",
                                "config": {},
                                "order_index": 30,
                            },
                        ],
                    ),
                )
            )

        return created