"use client";

import { useEffect, useMemo, useState } from "react";
import { calculateProgress } from "@/shared/utils/progress";
import { isRequiredFilled } from "@/shared/utils/validators";
import { ClientForm } from "@/features/public-test/components/client-form";
import { ProgressBar } from "@/features/public-test/components/progress-bar";
import { QuestionRenderer } from "@/features/public-test/components/question-renderer";
import { SubmitScreen } from "@/features/public-test/components/submit-screen";
import { getPublicTest, submitPublicTest } from "@/features/public-test/api";
import {
  AnswerValue,
  ClientIdentity,
  PublicTest,
} from "@/features/public-test/model";
import { LoadingBlock } from "@/shared/ui/loading-block";
import { PageTitle } from "@/shared/ui/page-title";
import { SectionCard } from "@/shared/ui/section-card";

type Props = {
  token: string;
};

export function PublicTestScreen({ token }: Props) {
  const [test, setTest] = useState<PublicTest | null>(null);
  const [loading, setLoading] = useState(true);
  const [client, setClient] = useState<ClientIdentity>({});
  const [answers, setAnswers] = useState<Record<string, AnswerValue>>({});
  const [submitted, setSubmitted] = useState(false);
  const [message, setMessage] = useState("");
  const [submitting, setSubmitting] = useState(false);
  const [submissionId, setSubmissionId] = useState("");

  useEffect(() => {
    async function load() {
      try {
        const data = await getPublicTest(token);
        setTest(data);
      } catch (error) {
        console.error(error);
      } finally {
        setLoading(false);
      }
    }

    load();
  }, [token]);

  const progress = useMemo(() => {
    if (!test) return 0;

    const answered = test.questions.filter((question) =>
      isRequiredFilled(answers[question.id])
    ).length;

    return calculateProgress(test.questions.length, answered);
  }, [answers, test]);

  function validateClient() {
    if (!test) return false;

    for (const field of test.clientFields) {
      if (!field.required) continue;

      if (!isRequiredFilled(client[field.code])) {
        alert(`Заполните поле: ${field.label}`);
        return false;
      }
    }

    return true;
  }

  function validateQuestions() {
    if (!test) return false;

    for (const question of test.questions) {
      if (!question.required) continue;

      if (!isRequiredFilled(answers[question.id])) {
        alert(`Ответьте на вопрос: ${question.title}`);
        return false;
      }
    }

    return true;
  }

  function normalizeClientValue(value: unknown): string {
    if (value === null || value === undefined) return "";
    if (typeof value === "string") return value.trim();
    if (typeof value === "number" || typeof value === "boolean") return String(value);
    return "";
  }

  function normalizeAnswerValue(value: AnswerValue): { value: unknown } {
    if (value !== null && typeof value === "object" && !Array.isArray(value)) {
      return value as { value: unknown };
    }

    return { value };
  }

  async function handleSubmit() {
    if (!test) return;
    if (!validateClient()) return;
    if (!validateQuestions()) return;

    try {
      setSubmitting(true);

      const payload = {
        client: {
          full_name: normalizeClientValue(
            client.full_name ?? client.fullName ?? client.fio ?? client.name
          ),
          email: normalizeClientValue(client.email),
          phone: normalizeClientValue(client.phone),
        },
        answers: test.questions.map((question) => ({
          question_id: question.id,
          question_code: question.code,
          value: normalizeAnswerValue(answers[question.id]),
        })),
      };

      const result = await submitPublicTest(token, payload);

      setSubmissionId(result.id || "");
      setMessage(result.message || "Ваши ответы успешно сохранены.");
      setSubmitted(true);
    } catch (error) {
      console.error(error);
      alert("Не удалось отправить ответы");
    } finally {
      setSubmitting(false);
    }
  }

  if (loading) {
    return <LoadingBlock />;
  }

  if (!test) {
    return <div style={{ padding: 24 }}>Тест не найден</div>;
  }

  if (submitted) {
    return (
      <div>
        <SubmitScreen
          title="Спасибо за прохождение теста"
          message={message || "Ваши ответы успешно сохранены."}
        />
        {submissionId && (
          <div style={{ maxWidth: 700, margin: "0 auto", padding: 24 }}>
            <p>
              <strong>Submission ID:</strong> {submissionId}
            </p>
          </div>
        )}
      </div>
    );
  }

  return (
    <main
      style={{
        maxWidth: 920,
        margin: "0 auto",
        padding: "32px 16px 64px",
        minHeight: "100vh",
        background: "#f9fafb",
      }}
    >
      <PageTitle title={test.title} subtitle={test.description} />

      <ProgressBar value={progress} />

      <SectionCard>
        <h2 style={{ marginBottom: 16 }}>Данные клиента</h2>
        <ClientForm fields={test.clientFields} value={client} onChange={setClient} />
      </SectionCard>

      <div style={{ height: 20 }} />

      <div style={{ display: "grid", gap: 16 }}>
        {test.questions.map((question, index) => (
          <SectionCard key={question.id}>
            <div style={{ marginBottom: 10, color: "#6b7280" }}>
              Вопрос {index + 1}
              {question.required ? " · обязательный" : ""}
            </div>

            <QuestionRenderer
              question={question}
              value={answers[question.id]}
              onChange={(value) =>
                setAnswers((prev) => ({
                  ...prev,
                  [question.id]: value,
                }))
              }
            />
          </SectionCard>
        ))}
      </div>

      <div style={{ marginTop: 24 }}>
        <button
          type="button"
          onClick={handleSubmit}
          disabled={submitting}
          style={{
            padding: "14px 18px",
            borderRadius: 12,
            border: "none",
            background: submitting ? "#93c5fd" : "#2563eb",
            color: "#fff",
            fontSize: 16,
            fontWeight: 700,
            cursor: submitting ? "not-allowed" : "pointer",
          }}
        >
          {submitting ? "Отправка..." : "Отправить ответы"}
        </button>
      </div>
    </main>
  );
}