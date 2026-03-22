import { Card } from "@/components/ui/card";
import { Badge } from "@/components/ui/badge";

interface MetricItem {
  label: string;
  value: string;
  level: "high" | "medium" | "low";
}

interface SubmissionMetricsCardProps {
  items: MetricItem[];
}

function getMetricVariant(level: MetricItem["level"]) {
  switch (level) {
    case "high":
      return "success";
    case "medium":
      return "warning";
    case "low":
      return "default";
    default:
      return "default";
  }
}

function getMetricLabel(level: MetricItem["level"]) {
  switch (level) {
    case "high":
      return "Высокий";
    case "medium":
      return "Средний";
    case "low":
      return "Низкий";
    default:
      return level;
  }
}

export function SubmissionMetricsCard({
  items,
}: SubmissionMetricsCardProps) {
  return (
    <Card>
      <div className="submission-section-card">
        <h3 className="submission-section-card__title">Метрики и результаты</h3>

        <div className="submission-metrics-list">
          {items.map((item) => (
            <div key={item.label} className="submission-metric-item">
              <div>
                <p className="submission-metric-item__label">{item.label}</p>
                <p className="submission-metric-item__value">{item.value}</p>
              </div>

              <Badge variant={getMetricVariant(item.level)}>
                {getMetricLabel(item.level)}
              </Badge>
            </div>
          ))}
        </div>
      </div>
    </Card>
  );
}