import { BuilderOption } from "../model";

type Props = {
  options: BuilderOption[];
  onChangeOption: (optionId: string, field: "label" | "value", value: string) => void;
  onAddOption: () => void;
};

export function OptionEditor({
  options,
  onChangeOption,
  onAddOption,
}: Props) {
  return (
    <div style={{ display: "grid", gap: 8 }}>
      <div
        style={{
          display: "flex",
          justifyContent: "space-between",
          alignItems: "center",
        }}
      >
        <strong>Варианты ответа</strong>
        <button type="button" onClick={onAddOption}>
          + Добавить вариант
        </button>
      </div>

      {options.length === 0 ? (
        <div style={{ color: "#6b7280" }}>Пока нет вариантов ответа</div>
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
            onChange={(e) =>
              onChangeOption(option.id, "label", e.target.value)
            }
            placeholder="Название"
            style={{
              padding: "10px 12px",
              borderRadius: 10,
              border: "1px solid #d1d5db",
            }}
          />
          <input
            value={option.value}
            onChange={(e) =>
              onChangeOption(option.id, "value", e.target.value)
            }
            placeholder="Значение"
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