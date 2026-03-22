import { BuilderTest } from "../model";

type Props = {
  test: BuilderTest;
};

export function PreviewPanel({ test }: Props) {
  const questionCount = test.sections.reduce(
    (acc, section) => acc + section.questions.length,
    0
  );

  return (
    <div style={{ display: "grid", gap: 12 }}>
      <h3>Превью теста</h3>

      <div
        style={{
          padding: 16,
          borderRadius: 12,
          border: "1px solid #d1d5db",
          background: "#fff",
        }}
      >
        <div style={{ fontWeight: 700, marginBottom: 8 }}>{test.title}</div>
        <div style={{ color: "#6b7280", marginBottom: 8 }}>
          {test.description || "Без описания"}
        </div>
        <div>Разделов: {test.sections.length}</div>
        <div>Вопросов: {questionCount}</div>
      </div>
    </div>
  );
}