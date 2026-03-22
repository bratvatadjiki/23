import { BuilderOption } from "../model";

type Props = {
  options: BuilderOption[];
};

export function OptionEditor({ options }: Props) {
  return (
    <div style={{ display: "grid", gap: 8 }}>
      <strong>Варианты ответа</strong>

      {options.length === 0 ? (
        <div style={{ color: "#6b7280" }}>У этого вопроса нет вариантов ответа</div>
      ) : null}

      {options.map((option) => (
        <div
          key={option.id}
          style={{
            display: "grid",
            gridTemplateColumns: "1fr 1fr",
            gap: 8,
          }}
        >
          <input
            value={option.label}
            readOnly
            style={{
              padding: "10px 12px",
              borderRadius: 10,
              border: "1px solid #d1d5db",
            }}
          />
          <input
            value={option.value}
            readOnly
            style={{
              padding: "10px 12px",
              borderRadius: 10,
              border: "1px solid #d1d5db",
            }}
          />
        </div>
      ))}
    </div>
  );
}