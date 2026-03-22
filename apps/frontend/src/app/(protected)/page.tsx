import { Badge } from "@/components/ui/badge";
import { Card } from "@/components/ui/card";
import { PageContainer } from "@/components/common/page-container";
import { PageTitle } from "@/components/common/page-title";

const quickStats = [
  { label: "Активных тестов", value: "6" },
  { label: "Прохождений сегодня", value: "14" },
  { label: "Отправлено отчётов", value: "8" },
];

export default function DashboardPage() {
  return (
    <PageContainer>
      <PageTitle
        title="Dashboard"
        subtitle="Обзор кабинета психолога и администратора"
      />

      <div className="dashboard-grid">
        {quickStats.map((item) => (
          <Card key={item.label}>
            <div className="dashboard-stat">
              <p className="dashboard-stat__label">{item.label}</p>
              <h3 className="dashboard-stat__value">{item.value}</h3>
            </div>
          </Card>
        ))}
      </div>

      <div className="dashboard-grid dashboard-grid--2">
        <Card>
          <div className="dashboard-card-header">
            <h3 className="dashboard-card-title">Статус доступа</h3>
            <Badge variant="success">Активен</Badge>
          </div>

          <p className="dashboard-card-text">
            Доступ к платформе активен до <strong>31.12.2026</strong>.
          </p>
          <p className="dashboard-card-text">
            В следующем этапе здесь будет приходить дата из backend.
          </p>
        </Card>

        <Card>
          <div className="dashboard-card-header">
            <h3 className="dashboard-card-title">Быстрые действия</h3>
          </div>

          <ul className="dashboard-actions">
            <li>Перейти к профилю психолога</li>
            <li>Открыть список тестов</li>
            <li>Посмотреть прохождения</li>
          </ul>
        </Card>
      </div>
    </PageContainer>
  );
}