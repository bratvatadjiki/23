import { QuestionType } from "@/shared/constants/question-types";

export type BuilderOption = {
  id: string;
  label: string;
  value: string;
};

export type BuilderQuestion = {
  id: string;
  title: string;
  type: QuestionType;
  required: boolean;
  options: BuilderOption[];
};

export type BuilderSection = {
  id: string;
  title: string;
  questions: BuilderQuestion[];
};

export type BuilderTest = {
  id: string;
  title: string;
  description?: string;
  sections: BuilderSection[];
};

export const mockBuilderTest: BuilderTest = {
  id: "test-1",
  title: "Тест профориентации",
  description: "Базовая версия конструктора",
  sections: [
    {
      id: "section-1",
      title: "Раздел 1",
      questions: [
        {
          id: "q-1",
          title: "Ваш любимый тип деятельности?",
          type: "single_choice",
          required: true,
          options: [
            { id: "o-1", label: "Анализ", value: "analysis" },
            { id: "o-2", label: "Коммуникация", value: "social" },
          ],
        },
      ],
    },
  ],
};