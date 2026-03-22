import {
  REPORT_BLOCK_TYPES,
  ReportBlockType,
} from "@/shared/constants/report-block-types";

type Props = {
  onAddBlock: (type: ReportBlockType) => void;
};

export function BlockLibrary({ onAddBlock }: Props) {
  return (
    <div style={{ display: "grid", gap: 8 }}>
      <h3 style={{ marginBottom: 8 }}>Библиотека блоков</h3>

      {REPORT_BLOCK_TYPES.map((type) => (
        <button
          key={type}
          type="button"
          onClick={() => onAddBlock(type)}
          style={{
            textAlign: "left",
            padding: 12,
            border: "1px solid #d1d5db",
            borderRadius: 10,
            background: "#fff",
            cursor: "pointer",
          }}
        >
          + {type}
        </button>
      ))}
    </div>
  );
}