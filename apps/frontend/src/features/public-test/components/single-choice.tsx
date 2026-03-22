import { QuestionOption } from "../model";

type Props = {
  title: string;
  options: QuestionOption[];
  value: string;
  onChange: (value: string) => void;
};

export function SingleChoice({ title, options, value, onChange }: Props) {
  return (
    <div style={{ display: "grid", gap: 10 }}>
      <span>{title}</span>
      {options.map((option) => (
        <label key={option.value} style={{ display: "flex", gap: 8 }}>
          <input
            type="radio"
            checked={value === option.value}
            onChange={() => onChange(option.value)}
          />
          {option.label}
        </label>
      ))}
    </div>
  );
}