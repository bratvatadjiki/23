import { Card } from "@/components/ui/card";
import { Badge } from "@/components/ui/badge";

interface TestSummaryCardProps {
  title: string;
  status: "draft" | "published" | "archived";
  submissionsCount: number;
  lastSubmissionAt: string | null;
}

function getStatusVariant(status: TestSummaryCardProps["status"]) {
  switch (status) {
    case "published":
      return "success";
    case "draft":
      return "warning";
    case "archived":
      return "default";
    default:
      return "default";
  }
}

function getStatusLabel(status: TestSummaryCardProps["status"]) {
  switch (status) {
    case "published":
      return "Опубликован";
    case "draft":
      return "Черновик";
    case "archived":
      return "Архив";
    default:
      return status;
  }
}

export function TestSummaryCard({
  title,
  status,
  submissionsCount,
  lastSubmissionAt,
}: TestSummaryCardProps) {
  return (
    <Card>
      <div className="test-summary-card">
        <div className="test-summary-card__header">
          <h3 className="test-summary-card__title">{title}</h3>
          <Badge variant={getStatusVariant(status)}>
            {getStatusLabel(status)}
          </Badge>
        </div>

        <div className="test-summary-card__stats">
          <div>
            <p className="test-summary-card__label">Прохождений</p>
            <p className="test-summary-card__value">{submissionsCount}</p>
          </div>

          <div>
            <p className="test-summary-card__label">Последнее прохождение</p>
            <p className="test-summary-card__value">
              {lastSubmissionAt ?? "—"}
            </p>
          </div>
        </div>
      </div>
    </Card>
  );
}