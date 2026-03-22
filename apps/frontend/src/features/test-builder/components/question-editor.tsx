import { QUESTION_TYPES } from "@/shared/constants/question-types";
import { BuilderQuestion } from "../model";
import { OptionEditor } from "./option-editor";

type Props = {
  question: BuilderQuestion | null;
  onChangeTitle: (title: string) => void;
  onChangeType: (type: BuilderQuestion["type"]) => void;
  onChangeRequired: (required: boolean) => void;
  onChangeOption: (optionId: string, field: "label" | "value", value: string) => void;
  onAddOption: () => void;
};

export function QuestionEditor({
  question,
  onChangeTitle,
  onChangeType,
  onChangeRequired,
  onChangeOption,
  onAddOption,
}: Props) {
  if (!question) {
    return <div>Выберите вопрос</div>;
  }

  const hasOptions =
    question.type === "single_choice" || question.type === "multiple_choice";

  return (
    <div style={{ display: "grid", gap: 16 }}>
      <h3>Редактор вопроса</h3>

      <label style={{ display: "grid", gap: 6 }}>
        <span>Название вопроса</span>
        <input
          value={question.title}
          onChange={(e) => onChangeTitle(e.target.value)}
          style={{
            padding: "10px 12px",
            borderRadius: 10,
            border: "1px solid #d1d5db",
          }}
        />
      </label>

      <label style={{ display: "grid", gap: 6 }}>
        <span>Тип вопроса</span>
        <select
          value={question.type}
          onChange={(e) => onChangeType(e.target.value as BuilderQuestion["type"])}
          style={{
            padding: "10px 12px",
            borderRadius: 10,
            border: "1px solid #d1d5db",
          }}
        >
          {QUESTION_TYPES.map((type) => (
            <option key={type} value={type}>
              {type}
            </option>
          ))}
        </select>
      </label>

      <label
        style={{
          display: "flex",
          alignItems: "center",
          gap: 8,
        }}
      >
        <input
          type="checkbox"
          checked={question.required}
          onChange={(e) => onChangeRequired(e.target.checked)}
        />
        Обязательный вопрос
      </label>

      {hasOptions ? (
        <OptionEditor
          options={question.options}
          onChangeOption={onChangeOption}
          onAddOption={onAddOption}
        />
      ) : null}
    </div>
  );
}