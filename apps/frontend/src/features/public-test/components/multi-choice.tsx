import { QuestionOption } from "../model";

type Props = {
  title: string;
  options: QuestionOption[];
  value: string[];
  onChange: (value: string[]) => void;
};

export function MultiChoice({ title, options, value, onChange }: Props) {
  function toggle(optionValue: string) {
    if (value.includes(optionValue)) {
      onChange(value.filter((item) => item !== optionValue));
      return;
    }
    onChange([...value, optionValue]);
  }

  return (
    <div style={{ display: "grid", gap: 10 }}>
      <span>{title}</span>
      {options.map((option) => (
        <label key={option.value} style={{ display: "flex", gap: 8 }}>
          <input
            type="checkbox"
            checked={value.includes(option.value)}
            onChange={() => toggle(option.value)}
          />
          {option.label}
        </label>
      ))}
    </div>
  );
}