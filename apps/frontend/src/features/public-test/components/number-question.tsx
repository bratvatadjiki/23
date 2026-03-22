type Props = {
  title: string;
  value: number | "";
  onChange: (value: number | "") => void;
};

export function NumberQuestion({ title, value, onChange }: Props) {
  return (
    <label style={{ display: "grid", gap: 8 }}>
      <span>{title}</span>
      <input
        type="number"
        value={value}
        onChange={(e) => onChange(e.target.value === "" ? "" : Number(e.target.value))}
      />
    </label>
  );
}