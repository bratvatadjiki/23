import { Card } from "@/components/ui/card";
import { Badge } from "@/components/ui/badge";

interface SubmissionInfoCardProps {
  submissionId: string;
  testName: string;
  reportStatus: "ready" | "pending";
  sourceType: string;
}

export function SubmissionInfoCard({
  submissionId,
  testName,
  reportStatus,
  sourceType,
}: SubmissionInfoCardProps) {
  return (
    <Card>
      <div className="submission-section-card">
        <h3 className="submission-section-card__title">Служебная информация</h3>

        <div className="submission-info-list">
          <div className="submission-info-row">
            <span className="submission-info-row__label">ID результата</span>
            <span className="submission-info-row__value">{submissionId}</span>
          </div>

          <div className="submission-info-row">
            <span className="submission-info-row__label">Тест</span>
            <span className="submission-info-row__value">{testName}</span>
          </div>

          <div className="submission-info-row">
            <span className="submission-info-row__label">Источник</span>
            <span className="submission-info-row__value">{sourceType}</span>
          </div>

          <div className="submission-info-row">
            <span className="submission-info-row__label">Статус отчёта</span>
            <span className="submission-info-row__value">
              <Badge variant={reportStatus === "ready" ? "success" : "warning"}>
                {reportStatus === "ready" ? "Готов" : "Генерируется"}
              </Badge>
            </span>
          </div>
        </div>
      </div>
    </Card>
  );
}