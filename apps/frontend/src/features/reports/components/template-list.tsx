import { ReportTemplate } from "../model";

type Props = {
  templates: ReportTemplate[];
  activeId: string | null;
  onSelect: (id: string) => void;
};

export function TemplateList({ templates, activeId, onSelect }: Props) {
  return (
    <div style={{ display: "grid", gap: 10 }}>
      <h3 style={{ marginBottom: 8 }}>Шаблоны</h3>

      {templates.map((template) => (
        <button
          key={template.id}
          type="button"
          onClick={() => onSelect(template.id)}
          style={{
            textAlign: "left",
            padding: 12,
            border: "1px solid #d1d5db",
            borderRadius: 12,
            background: activeId === template.id ? "#dbeafe" : "#fff",
            cursor: "pointer",
          }}
        >
          <div style={{ fontWeight: 600 }}>{template.title}</div>
          <div style={{ fontSize: 12, color: "#6b7280" }}>
            Аудитория: {template.audience}
          </div>
        </button>
      ))}
    </div>
  );
}