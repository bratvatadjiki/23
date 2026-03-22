import Link from "next/link";
import { Card } from "@/components/ui/card";

export function QuickActionsCard() {
  return (
    <Card>
      <div className="dashboard-block">
        <h3 className="dashboard-block__title">Быстрые действия</h3>

        <div className="quick-actions-list">
          <Link href="/profile" className="quick-actions-list__item">
            Перейти в профиль психолога
          </Link>

          <Link href="/tests" className="quick-actions-list__item">
            Открыть список тестов
          </Link>

          <Link href="/admin/psychologists" className="quick-actions-list__item">
            Управление психологами
          </Link>
        </div>
      </div>
    </Card>
  );
}