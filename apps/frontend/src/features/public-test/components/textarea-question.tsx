type Props = {
  title: string;
  value: string;
  onChange: (value: string) => void;
};

export function TextareaQuestion({ title, value, onChange }: Props) {
  return (
    <label style={{ display: "grid", gap: 8 }}>
      <span>{title}</span>
      <textarea
        value={value}
        onChange={(e) => onChange(e.target.value)}
        rows={4}
        style={{ padding: "12px 14px", border: "1px solid #d1d5db", borderRadius: 10 }}
      />
    </label>
  );
}