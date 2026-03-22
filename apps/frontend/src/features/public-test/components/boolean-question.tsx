type Props = {
  title: string;
  value: boolean | undefined;
  onChange: (value: boolean) => void;
};

export function BooleanQuestion({ title, value, onChange }: Props) {
  return (
    <div style={{ display: "grid", gap: 10 }}>
      <span>{title}</span>
      <div style={{ display: "flex", gap: 10 }}>
        <button type="button" onClick={() => onChange(true)}>
          Да {value === true ? "✓" : ""}
        </button>
        <button type="button" onClick={() => onChange(false)}>
          Нет {value === false ? "✓" : ""}
        </button>
      </div>
    </div>
  );
}