import { apiGet } from "@/shared/api/client";
import { endpoints } from "@/shared/api/endpoints";
import { PublicTest, Question } from "./model";

type BackendPublicTest = {
  link_title: string;
  test_id: string;
  test_title: string;
  test_description?: string;
  intake_fields?: {
    fields?: Array<{
      code: string;
      label: string;
      type: string;
      required: boolean;
      system?: boolean;
    }>;
  };
  sections?: Array<{
    id: string;
    title: string;
    description?: string;
    order_index?: number;
    questions?: Array<{
      id: string;
      code: string;
      type: string;
      title: string;
      description?: string;
      required: boolean;
      order_index?: number;
      settings?: Record<string, unknown>;
      options?: Array<{
        id?: string;
        label: string;
        value: string;
        score_value?: number;
        color_hex?: string | null;
      }>;
    }>;
  }>;
};

function normalizePublicTest(token: string, data: BackendPublicTest): PublicTest {
  const questions: Question[] =
    data.sections?.flatMap((section) =>
      (section.questions || []).map((question) => ({
        id: question.id,
        code: question.code,
        type: question.type as Question["type"],
        title: question.title,
        description: question.description,
        required: question.required,
        order_index: question.order_index,
        settings: question.settings || {},
        options: (question.options || []).map((option) => ({
          id: option.id,
          label: option.label,
          value: option.value,
          score_value: option.score_value,
          color_hex: option.color_hex,
        })),
      }))
    ) || [];

  return {
    token,
    title: data.test_title,
    description: data.test_description,
    linkTitle: data.link_title,
    testId: data.test_id,
    clientFields: data.intake_fields?.fields || [],
    questions,
  };
}

export async function getPublicTest(token: string): Promise<PublicTest> {
  const data = await apiGet<BackendPublicTest>(endpoints.publicTest(token));
  return normalizePublicTest(token, data);
}

export async function submitPublicTest(
  token: string,
  payload: {
    client: {
      full_name: string;
      email: string;
      phone: string;
    };
    answers: Array<{
      question_id: string;
      question_code: string;
      value: {
        value: unknown;
      };
    }>;
  }
) {
  const res = await fetch(`http://localhost:8000/api/v1/public/links/${token}/submit`, {
    method: "POST",
    headers: {
      "Content-Type": "application/json",
    },
    body: JSON.stringify(payload),
  });

  if (!res.ok) {
    const text = await res.text();
    throw new Error(text || "Не удалось отправить ответы");
  }

  return res.json();
}