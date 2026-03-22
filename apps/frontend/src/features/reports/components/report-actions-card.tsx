import { Card } from "@/components/ui/card";
import { Button } from "@/components/ui/button";

export function ReportActionsCard() {
  return (
    <Card>
      <div className="submission-section-card">
        <h3 className="submission-section-card__title">Действия с отчётами</h3>

        <p className="report-actions-description">
          Здесь психолог может открыть HTML-версию или скачать DOCX-отчёт для
          клиента и для внутреннего использования.
        </p>

        <div className="report-actions-grid">
          <Button>HTML отчёт для клиента</Button>
          <Button>DOCX отчёт для клиента</Button>
          <Button>HTML отчёт для психолога</Button>
          <Button>DOCX отчёт для психолога</Button>
        </div>
      </div>
    </Card>
  );
}