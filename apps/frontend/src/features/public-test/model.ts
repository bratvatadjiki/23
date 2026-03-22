export type QuestionType =
  | "text"
  | "textarea"
  | "single_choice"
  | "multiple_choice"
  | "boolean"
  | "number"
  | "scale"
  | "date_time"
  | "color_order";

export type ClientField = {
  code: string;
  label: string;
  type: string;
  required: boolean;
  system?: boolean;
};

export type QuestionOption = {
  id?: string;
  label: string;
  value: string;
  score_value?: number;
  color_hex?: string | null;
};

export type Question = {
  id: string;
  code: string;
  type: QuestionType;
  title: string;
  description?: string;
  required: boolean;
  order_index?: number;
  options?: QuestionOption[];
  min?: number;
  max?: number;
  settings?: Record<string, unknown>;
};

export type PublicTest = {
  token: string;
  title: string;
  description?: string;
  linkTitle?: string;
  testId?: string;
  clientFields: ClientField[];
  questions: Question[];
};

export type ClientIdentity = Record<string, string>;

export type AnswerValue =
  | string
  | number
  | boolean
  | string[]
  | { value: unknown }
  | null
  | undefined;

export type SubmissionPayload = {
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
};

export const mockPublicTest: PublicTest = {
  token: "mock-token",
  title: "Демо-тест",
  description: "Демо-режим",
  linkTitle: "Mock link",
  testId: "mock-test-id",
  clientFields: [
    {
      code: "full_name",
      label: "ФИО",
      type: "text",
      required: true,
      system: true,
    },
    {
      code: "email",
      label: "Email",
      type: "email",
      required: true,
      system: true,
    },
    {
      code: "phone",
      label: "Телефон",
      type: "text",
      required: true,
      system: true,
    },
  ],
  questions: [
    {
      id: "mock-q1",
      code: "q1",
      type: "single_choice",
      title: "Что вам нравится больше?",
      description: "Выберите один вариант",
      required: true,
      options: [
        { label: "Анализировать", value: "analysis" },
        { label: "Помогать людям", value: "help" },
        { label: "Создавать новое", value: "create" },
      ],
    },
  ],
};