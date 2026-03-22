import { ReportBlock } from "../model";

type Props = {
  block: ReportBlock | null;
  onRename: (title: string) => void;
};

export function BlockSettings({ block, onRename }: Props) {
  return (
    <div
      style={{
        padding: 16,
        border: "1px solid #d1d5db",
        borderRadius: 12,
        background: "#fff",
      }}
    >
      <h3 style={{ marginBottom: 12 }}>Настройки блока</h3>

      {!block ? (
        <p style={{ margin: 0, color: "#6b7280" }}>
          Выберите блок на полотне шаблона.
        </p>
      ) : (
        <div style={{ display: "grid", gap: 12 }}>
          <label style={{ display: "grid", gap: 6 }}>
            <span>Название блока</span>
            <input
              value={block.title}
              onChange={(e) => onRename(e.target.value)}
              style={{
                padding: "10px 12px",
                borderRadius: 10,
                border: "1px solid #d1d5db",
              }}
            />
          </label>

          <div style={{ fontSize: 14, color: "#6b7280" }}>
            Тип блока: <strong>{block.type}</strong>
          </div>
        </div>
      )}
    </div>
  );
}