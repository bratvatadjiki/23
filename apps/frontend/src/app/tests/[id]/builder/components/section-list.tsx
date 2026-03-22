import { BuilderSection } from "../model";

type Props = {
  sections: BuilderSection[];
  activeSectionId: string | null;
  onSelect: (sectionId: string) => void;
};

export function SectionList({ sections, activeSectionId, onSelect }: Props) {
  return (
    <div style={{ display: "grid", gap: 10 }}>
      <h3 style={{ marginBottom: 8 }}>Разделы</h3>

      {sections.map((section) => (
        <button
          key={section.id}
          type="button"
          onClick={() => onSelect(section.id)}
          style={{
            textAlign: "left",
            padding: 12,
            borderRadius: 12,
            border: "1px solid #d1d5db",
            background: activeSectionId === section.id ? "#dbeafe" : "#fff",
            cursor: "pointer",
          }}
        >
          {section.title}
        </button>
      ))}
    </div>
  );
}