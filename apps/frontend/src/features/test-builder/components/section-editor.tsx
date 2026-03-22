import { BuilderSection } from "../model";

type Props = {
  section: BuilderSection | null;
  onChangeTitle: (title: string) => void;
};

export function SectionEditor({ section, onChangeTitle }: Props) {
  if (!section) {
    return <div>Выберите раздел</div>;
  }

  return (
    <div style={{ display: "grid", gap: 12 }}>
      <h3>Редактор раздела</h3>

      <label style={{ display: "grid", gap: 6 }}>
        <span>Название раздела</span>
        <input
          value={section.title}
          onChange={(e) => onChangeTitle(e.target.value)}
          style={{
            padding: "10px 12px",
            borderRadius: 10,
            border: "1px solid #d1d5db",
          }}
        />
      </label>
    </div>
  );
}