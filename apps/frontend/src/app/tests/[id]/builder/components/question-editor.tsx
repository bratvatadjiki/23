import { BuilderQuestion } from "../model";
import { OptionEditor } from "./option-editor";

type Props = {
  question: BuilderQuestion | null;
};

export function QuestionEditor({ question }: Props) {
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
          readOnly
          style={{
            padding: "10px 12px",
            borderRadius: 10,
            border: "1px solid #d1d5db",
          }}
        />
      </label>

      <label style={{ display: "grid", gap: 6 }}>
        <span>Тип вопроса</span>
        <input
          value={question.type}
          readOnly
          style={{
            padding: "10px 12px",
            borderRadius: 10,
            border: "1px solid #d1d5db",
          }}
        />
      </label>

      <label style={{ display: "grid", gap: 6 }}>
        <span>Обязательный</span>
        <input
          value={question.required ? "Да" : "Нет"}
          readOnly
          style={{
            padding: "10px 12px",
            borderRadius: 10,
            border: "1px solid #d1d5db",
          }}
        />
      </label>

      {hasOptions ? <OptionEditor options={question.options} /> : null}
    </div>
  );
}