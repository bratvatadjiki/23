import { Card } from "@/components/ui/card";
import { Badge } from "@/components/ui/badge";

export function SystemOverviewCard() {
  return (
    <Card>
      <div className="dashboard-block">
        <div className="dashboard-block__header">
          <h3 className="dashboard-block__title">Состояние системы</h3>
          <Badge variant="success">Готово к демо</Badge>
        </div>

        <div className="system-overview-list">
          <div className="system-overview-list__row">
            <span>Авторизация</span>
            <strong>Готово</strong>
          </div>

          <div className="system-overview-list__row">
            <span>Кабинет психолога</span>
            <strong>Готово</strong>
          </div>

          <div className="system-overview-list__row">
            <span>Прохождения и результаты</span>
            <strong>Готово</strong>
          </div>

          <div className="system-overview-list__row">
            <span>Отчётные действия</span>
            <strong>Foundation готов</strong>
          </div>
        </div>
      </div>
    </Card>
  );
}