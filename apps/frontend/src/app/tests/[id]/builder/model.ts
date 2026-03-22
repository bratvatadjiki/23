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
        {
          id: "q-2",
          title: "Что вам ближе?",
          type: "multiple_choice",
          required: true,
          options: [
            { id: "o-3", label: "Работа с числами", value: "numbers" },
            { id: "o-4", label: "Работа с людьми", value: "people" },
          ],
        },
      ],
    },
    {
      id: "section-2",
      title: "Раздел 2",
      questions: [
        {
          id: "q-3",
          title: "Насколько вам нравится обучение?",
          type: "scale",
          required: true,
          options: [],
        },
      ],
    },
  ],
};