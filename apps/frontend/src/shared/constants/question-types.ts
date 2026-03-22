export const QUESTION_TYPES = [
  "text",
  "textarea",
  "single_choice",
  "multiple_choice",
  "boolean",
  "number",
  "scale",
  "date_time",
  "color_order",
] as const;

export type QuestionType = (typeof QUESTION_TYPES)[number];