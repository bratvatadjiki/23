import { BuilderQuestion } from "../model";

type Props = {
  questions: BuilderQuestion[];
  activeQuestionId: string | null;
  onSelect: (questionId: string) => void;
};

export function QuestionList({ questions, activeQuestionId, onSelect }: Props) {
  return (
    <div style={{ display: "grid", gap: 10 }}>
      <h3 style={{ marginBottom: 8 }}>Вопросы</h3>

      {questions.map((question) => (
        <button
          key={question.id}
          type="button"
          onClick={() => onSelect(question.id)}
          style={{
            textAlign: "left",
            padding: 12,
            borderRadius: 12,
            border: "1px solid #d1d5db",
            background: activeQuestionId === question.id ? "#dbeafe" : "#fff",
            cursor: "pointer",
          }}
        >
          <div style={{ fontWeight: 600 }}>{question.title}</div>
          <div style={{ fontSize: 12, color: "#6b7280" }}>
            Тип: {question.type}
          </div>
        </button>
      ))}
    </div>
  );
}