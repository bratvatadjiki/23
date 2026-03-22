import { AnswerValue, Question } from "../model";
import { BooleanQuestion } from "./boolean-question";
import { MultiChoice } from "./multi-choice";
import { NumberQuestion } from "./number-question";
import { ScaleQuestion } from "./scale-question";
import { SingleChoice } from "./single-choice";
import { TextQuestion } from "./text-question";
import { TextareaQuestion } from "./textarea-question";

type Props = {
  question: Question;
  value: AnswerValue | undefined;
  onChange: (value: AnswerValue) => void;
};

export function QuestionRenderer({ question, value, onChange }: Props) {
  switch (question.type) {
    case "text":
      return <TextQuestion title={question.title} value={String(value ?? "")} onChange={onChange} />;
    case "textarea":
      return <TextareaQuestion title={question.title} value={String(value ?? "")} onChange={onChange} />;
    case "single_choice":
      return (
        <SingleChoice
          title={question.title}
          options={question.options || []}
          value={String(value ?? "")}
          onChange={onChange}
        />
      );
    case "multiple_choice":
      return (
        <MultiChoice
          title={question.title}
          options={question.options || []}
          value={Array.isArray(value) ? value : []}
          onChange={onChange}
        />
      );
    case "boolean":
      return (
        <BooleanQuestion
          title={question.title}
          value={typeof value === "boolean" ? value : undefined}
          onChange={onChange}
        />
      );
    case "number":
      return (
        <NumberQuestion
          title={question.title}
          value={typeof value === "number" ? value : ""}
          onChange={onChange}
        />
      );
    case "scale":
      return (
        <ScaleQuestion
          title={question.title}
          value={typeof value === "number" ? value : ""}
          min={question.min}
          max={question.max}
          onChange={onChange}
        />
      );
    default:
      return <div>Тип вопроса пока не поддерживается: {question.type}</div>;
  }
}