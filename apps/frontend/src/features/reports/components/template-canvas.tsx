import { ReportTemplate } from "../model";

type Props = {
  template: ReportTemplate | null;
  activeBlockId: string | null;
  onSelectBlock: (blockId: string) => void;
  onDeleteBlock: (blockId: string) => void;
};

export function TemplateCanvas({
  template,
  activeBlockId,
  onSelectBlock,
  onDeleteBlock,
}: Props) {
  if (!template) {
    return <div>Выберите шаблон</div>;
  }

  return (
    <div style={{ display: "grid", gap: 10 }}>
      <h3 style={{ marginBottom: 8 }}>Полотно шаблона</h3>

      {template.blocks.map((block) => {
        const isActive = activeBlockId === block.id;

        return (
          <div
            key={block.id}
            style={{
              padding: 12,
              border: isActive ? "2px solid #2563eb" : "1px solid #d1d5db",
              borderRadius: 10,
              background: "#fff",
              display: "flex",
              justifyContent: "space-between",
              alignItems: "center",
              gap: 12,
            }}
          >
            <button
              type="button"
              onClick={() => onSelectBlock(block.id)}
              style={{
                flex: 1,
                textAlign: "left",
                background: "transparent",
                border: "none",
                cursor: "pointer",
              }}
            >
              <div style={{ fontWeight: 600 }}>{block.title}</div>
              <div style={{ fontSize: 12, color: "#6b7280" }}>{block.type}</div>
            </button>

            <button
              type="button"
              onClick={() => onDeleteBlock(block.id)}
              style={{ color: "#b91c1c" }}
            >
              Удалить
            </button>
          </div>
        );
      })}

      {template.blocks.length === 0 ? (
        <div style={{ color: "#6b7280" }}>В шаблоне пока нет блоков</div>
      ) : null}
    </div>
  );
}