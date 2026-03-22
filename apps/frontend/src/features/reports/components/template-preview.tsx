import { ReportTemplate } from "../model";

type Props = {
  template: ReportTemplate | null;
};

export function TemplatePreview({ template }: Props) {
  if (!template) {
    return <div>Нет шаблона для превью</div>;
  }

  return (
    <div
      style={{
        padding: 16,
        border: "1px solid #d1d5db",
        borderRadius: 12,
        background: "#fff",
      }}
    >
      <h3 style={{ marginBottom: 8 }}>Превью</h3>
      <p style={{ margin: "0 0 8px" }}>
        <strong>Шаблон:</strong> {template.title}
      </p>
      <p style={{ margin: "0 0 8px" }}>
        <strong>Аудитория:</strong> {template.audience}
      </p>
      <p style={{ margin: 0 }}>
        <strong>Блоков:</strong> {template.blocks.length}
      </p>
    </div>
  );
}