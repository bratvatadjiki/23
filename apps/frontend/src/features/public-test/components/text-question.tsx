type Props = {
  title: string;
  value: string;
  onChange: (value: string) => void;
};

export function TextQuestion({ title, value, onChange }: Props) {
  return (
    <label style={{ display: "grid", gap: 8 }}>
      <span>{title}</span>
      <input
        value={value}
        onChange={(e) => onChange(e.target.value)}
        style={{ padding: "12px 14px", border: "1px solid #d1d5db", borderRadius: 10 }}
      />
    </label>
  );
}