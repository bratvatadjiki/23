import { Card } from "@/components/ui/card";

interface SubmissionClientCardProps {
  fullName: string;
  phone: string;
  email: string;
  source: string;
  submittedAt: string;
}

export function SubmissionClientCard({
  fullName,
  phone,
  email,
  source,
  submittedAt,
}: SubmissionClientCardProps) {
  return (
    <Card>
      <div className="submission-client-card">
        <div className="submission-client-card__avatar">
          {fullName.charAt(0).toUpperCase()}
        </div>

        <div className="submission-client-card__content">
          <h3 className="submission-client-card__name">{fullName}</h3>

          <div className="submission-client-card__meta">
            <p><strong>Телефон:</strong> {phone}</p>
            <p><strong>Email:</strong> {email}</p>
            <p><strong>Источник:</strong> {source}</p>
            <p><strong>Дата прохождения:</strong> {submittedAt}</p>
          </div>
        </div>
      </div>
    </Card>
  );
}