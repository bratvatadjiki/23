import html
import io
from statistics import mean

from docx import Document

from app.models.report_template import ReportTemplate
from app.models.scoring_rule import ScoringRule
from app.services.report_template_service import ReportTemplateService
from app.services.submission_service import SubmissionService


class ReportService:
    def __init__(self, db):
        self.db = db
        self.submission_service = SubmissionService(db)
        self.template_service = ReportTemplateService(db)

    def build_html(self, psychologist_id: str, submission_id: str, audience: str, template_id: str | None = None) -> str:
        submission = self.submission_service.get_submission(psychologist_id, submission_id)
        template = self._resolve_template(submission.test_id, audience, template_id)
        context = self._build_context(submission, audience)
        return self._render_html(template, context)

    def build_docx(self, psychologist_id: str, submission_id: str, audience: str, template_id: str | None = None) -> io.BytesIO:
        submission = self.submission_service.get_submission(psychologist_id, submission_id)
        template = self._resolve_template(submission.test_id, audience, template_id)
        context = self._build_context(submission, audience)
        return self._render_docx(template, context)

    def _resolve_template(self, test_id: str, audience: str, template_id: str | None) -> ReportTemplate:
        if template_id:
            tpl = self.db.query(ReportTemplate).filter(ReportTemplate.id == template_id, ReportTemplate.test_id == test_id, ReportTemplate.audience == audience).first()
            if not tpl:
                raise ValueError("Report template not found")
            return tpl
        return self.template_service.get_default_template(test_id, audience)

    def _build_context(self, submission, audience: str) -> dict:
        rules = self.db.query(ScoringRule).filter(ScoringRule.test_id == submission.test_id).all()
        rule_map = {item.code: item for item in rules}
        metrics = []
        for code, value in (submission.metrics_snapshot or {}).items():
            rule = rule_map.get(code)
            metrics.append({
                "code": code,
                "title": rule.title if rule else code,
                "formula": rule.formula if rule else None,
                "value": value,
                "interpretation": self._metric_interpretation(rule, value),
            })
        return {
            "audience": audience,
            "audience_title": "Отчёт для клиента" if audience == "client" else "Отчёт для психолога",
            "client": submission.client_identity,
            "answers": submission.answers_snapshot or {},
            "metrics": metrics,
            "submission": submission,
        }

    def _metric_interpretation(self, rule, value) -> str:
        if not rule or not rule.interpretation:
            return ""
        data = rule.interpretation
        if isinstance(data, list):
            for item in data:
                min_v = item.get("min")
                max_v = item.get("max")
                if (min_v is None or value >= min_v) and (max_v is None or value <= max_v):
                    return item.get("text", "")
        if isinstance(data, dict):
            return str(data.get("text", ""))
        return str(data)

    def _render_html(self, template: ReportTemplate, context: dict) -> str:
        blocks = sorted(template.layout or [], key=lambda x: x.get("order_index", 0))
        rendered_blocks = [self._render_html_block(block, context) for block in blocks]
        return f"""
<!doctype html>
<html lang="ru">
<head>
  <meta charset="utf-8" />
  <title>{html.escape(template.title)}</title>
  <style>
    body {{ font-family: Arial, sans-serif; margin: 32px; color: #1f2937; }}
    h1,h2,h3 {{ margin: 0 0 12px; }}
    .muted {{ color: #6b7280; }}
    .card {{ border: 1px solid #e5e7eb; border-radius: 12px; padding: 16px; margin-bottom: 16px; }}
    table {{ width: 100%; border-collapse: collapse; margin-top: 8px; }}
    th, td {{ border: 1px solid #e5e7eb; padding: 8px; text-align: left; vertical-align: top; }}
    .metric-bar {{ background: #f3f4f6; border-radius: 8px; overflow: hidden; margin: 6px 0 12px; }}
    .metric-fill {{ background: #d1d5db; height: 18px; }}
  </style>
</head>
<body>
  {' '.join(rendered_blocks)}
</body>
</html>
"""

    def _render_html_block(self, block: dict, context: dict) -> str:
        block_type = block.get("type")
        config = block.get("config") or {}
        client = context["client"]
        if block_type == "title":
            text = config.get("text") or context["audience_title"]
            return f"<div class='card'><h1>{html.escape(str(text))}</h1><div class='muted'>{html.escape(context['submission'].submitted_at.isoformat() if context['submission'].submitted_at else '')}</div></div>"
        if block_type == "paragraph":
            return f"<div class='card'><p>{html.escape(str(config.get('text', '')))}</p></div>"
        if block_type == "client_info":
            return (
                "<div class='card'><h2>Данные клиента</h2>"
                f"<p><b>ФИО:</b> {html.escape(client.full_name or '-')}</p>"
                f"<p><b>Email:</b> {html.escape(client.email or '-')}</p>"
                f"<p><b>Телефон:</b> {html.escape(client.phone or '-')}</p>"
                f"<p><b>Дата рождения:</b> {html.escape(str(client.birth_date or '-'))}</p>"
                "</div>"
            )
        if block_type == "metrics_table":
            show_desc = bool(config.get("show_descriptions", True))
            rows = []
            for item in context["metrics"]:
                desc = f"<td>{html.escape(item['interpretation'] or '')}</td>" if show_desc else ""
                rows.append(f"<tr><td>{html.escape(item['title'])}</td><td>{html.escape(str(item['value']))}</td>{desc}</tr>")
            extra_head = "<th>Интерпретация</th>" if show_desc else ""
            return f"<div class='card'><h2>Метрики</h2><table><thead><tr><th>Метрика</th><th>Значение</th>{extra_head}</tr></thead><tbody>{''.join(rows) or '<tr><td colspan=3>Нет данных</td></tr>'}</tbody></table></div>"
        if block_type == "answers_table":
            rows = ''.join(f"<tr><td>{html.escape(str(k))}</td><td>{html.escape(str(v))}</td></tr>" for k, v in context['answers'].items())
            return f"<div class='card'><h2>Ответы</h2><table><thead><tr><th>Вопрос</th><th>Ответ</th></tr></thead><tbody>{rows or '<tr><td colspan=2>Нет данных</td></tr>'}</tbody></table></div>"
        if block_type == "chart":
            metric_codes = set(config.get("metric_codes") or [])
            metrics = [m for m in context["metrics"] if not metric_codes or m["code"] in metric_codes]
            if not metrics:
                metrics = context["metrics"]
            if not metrics:
                return "<div class='card'><h2>График</h2><p>Нет данных для графика</p></div>"
            max_value = max(float(item["value"]) for item in metrics) if metrics else 1.0
            lines = []
            for item in metrics:
                width = 0 if max_value == 0 else int(float(item['value']) / max_value * 100)
                lines.append(f"<div><div>{html.escape(item['title'])}: {html.escape(str(item['value']))}</div><div class='metric-bar'><div class='metric-fill' style='width:{width}%;'></div></div></div>")
            return f"<div class='card'><h2>График метрик</h2>{''.join(lines)}</div>"
        if block_type == "interpretation":
            metric_codes = set(config.get("metric_codes") or [])
            metrics = [m for m in context["metrics"] if not metric_codes or m["code"] in metric_codes]
            chunks = []
            for item in metrics:
                chunks.append(f"<p><b>{html.escape(item['title'])}:</b> {html.escape(item['interpretation'] or 'Интерпретация не задана')}</p>")
            return f"<div class='card'><h2>Интерпретация</h2>{''.join(chunks) or '<p>Нет данных</p>'}</div>"
        if block_type == "spacer":
            return "<div style='height: 16px;'></div>"
        return f"<div class='card'><p>Неизвестный блок: {html.escape(str(block_type))}</p></div>"

    def _render_docx(self, template: ReportTemplate, context: dict) -> io.BytesIO:
        doc = Document()
        blocks = sorted(template.layout or [], key=lambda x: x.get("order_index", 0))
        client = context["client"]
        for block in blocks:
            block_type = block.get("type")
            config = block.get("config") or {}
            if block_type == "title":
                doc.add_heading(config.get("text") or context["audience_title"], level=1)
            elif block_type == "paragraph":
                doc.add_paragraph(str(config.get("text", "")))
            elif block_type == "client_info":
                doc.add_heading("Данные клиента", level=2)
                doc.add_paragraph(f"ФИО: {client.full_name}")
                doc.add_paragraph(f"Email: {client.email or '-'}")
                doc.add_paragraph(f"Телефон: {client.phone or '-'}")
                doc.add_paragraph(f"Дата рождения: {client.birth_date or '-'}")
            elif block_type == "metrics_table":
                doc.add_heading("Метрики", level=2)
                show_desc = bool(config.get("show_descriptions", True))
                cols = 3 if show_desc else 2
                table = doc.add_table(rows=1, cols=cols)
                table.rows[0].cells[0].text = "Метрика"
                table.rows[0].cells[1].text = "Значение"
                if show_desc:
                    table.rows[0].cells[2].text = "Интерпретация"
                for item in context["metrics"]:
                    row = table.add_row().cells
                    row[0].text = item["title"]
                    row[1].text = str(item["value"])
                    if show_desc:
                        row[2].text = item["interpretation"] or ""
            elif block_type == "answers_table":
                doc.add_heading("Ответы", level=2)
                table = doc.add_table(rows=1, cols=2)
                table.rows[0].cells[0].text = "Вопрос"
                table.rows[0].cells[1].text = "Ответ"
                for k, v in context["answers"].items():
                    row = table.add_row().cells
                    row[0].text = str(k)
                    row[1].text = str(v)
            elif block_type == "chart":
                doc.add_heading("Сводка метрик", level=2)
                values = [float(item["value"]) for item in context["metrics"]] or [0.0]
                avg_value = mean(values)
                doc.add_paragraph(f"Среднее значение по метрикам: {avg_value:.2f}")
                for item in context["metrics"]:
                    doc.add_paragraph(f"{item['title']}: {item['value']}")
            elif block_type == "interpretation":
                doc.add_heading("Интерпретация", level=2)
                for item in context["metrics"]:
                    doc.add_paragraph(f"{item['title']}: {item['interpretation'] or 'Интерпретация не задана'}")
            elif block_type == "spacer":
                doc.add_paragraph("")
        buf = io.BytesIO()
        doc.save(buf)
        buf.seek(0)
        return buf
