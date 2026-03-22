type Props = {
  title: string;
  value: number | "";
  min?: number;
  max?: number;
  onChange: (value: number) => void;
};

export function ScaleQuestion({
  title,
  value,
  min = 1,
  max = 10,
  onChange,
}: Props) {
  const current = value === "" ? min : Number(value);

  return (
    <div style={{ display: "grid", gap: 8 }}>
      <span>{title}</span>
      <input
        type="range"
        min={min}
        max={max}
        value={current}
        onChange={(e) => onChange(Number(e.target.value))}
      />
      <strong>{current}</strong>
    </div>
  );
}