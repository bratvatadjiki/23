import { Card } from "@/components/ui/card";

interface AnswerItem {
  question: string;
  answer: string;
}

interface SubmissionAnswersCardProps {
  items: AnswerItem[];
}

export function SubmissionAnswersCard({
  items,
}: SubmissionAnswersCardProps) {
  return (
    <Card>
      <div className="submission-section-card">
        <h3 className="submission-section-card__title">Ответы клиента</h3>

        <div className="submission-answers-list">
          {items.map((item, index) => (
            <div key={`${item.question}-${index}`} className="submission-answer-item">
              <p className="submission-answer-item__question">{item.question}</p>
              <p className="submission-answer-item__answer">{item.answer}</p>
            </div>
          ))}
        </div>
      </div>
    </Card>
  );
}