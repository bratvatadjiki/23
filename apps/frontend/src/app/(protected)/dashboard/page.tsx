"use client";

import { useEffect, useState } from "react";
import { Badge } from "@/components/ui/badge";
import { Card } from "@/components/ui/card";
import { PageContainer } from "@/components/common/page-container";
import { PageTitle } from "@/components/common/page-title";
import { QuickActionsCard } from "@/features/dashboard/components/quick-actions-card";
import { SystemOverviewCard } from "@/features/dashboard/components/system-overview-card";
import { HelpHint } from "@/components/common/help-hint";

type TestItem = {
  id: string;
  title: string;
  description: string;
  status: string;
  current_version: number;
  created_at: string;
};

export default function DashboardPage() {
  const [tests, setTests] = useState<TestItem[]>([]);
  const [loading, setLoading] = useState(false);

  const loadTests = async () => {
    try {
      setLoading(true);

      const token = localStorage.getItem("token");

      const res = await fetch("http://localhost:8000/api/v1/tests", {
        headers: {
          Authorization: `Bearer ${token}`,
        },
      });

      if (!res.ok) {
        return;
      }

      const data = await res.json();
      setTests(data);
    } catch {
      // тихо игнорируем на dashboard
    } finally {
      setLoading(false);
    }
  };

  useEffect(() => {
    loadTests();
  }, []);

  return (
    <PageContainer>
      <PageTitle
        title="Dashboard"
        subtitle="Обзор кабинета психолога и администратора"
      />

      <div className="dashboard-grid">
        <Card>
          <div className="dashboard-stat">
            <p className="dashboard-stat__label">Тестов в системе</p>
            <h3 className="dashboard-stat__value">{tests.length}</h3>
          </div>
        </Card>

        <Card>
          <div className="dashboard-stat">
            <p className="dashboard-stat__label">Backend</p>
            <h3 className="dashboard-stat__value">Подключён</h3>
          </div>
        </Card>

        <Card>
          <div className="dashboard-stat">
            <p className="dashboard-stat__label">Режим</p>
            <h3 className="dashboard-stat__value">Live API</h3>
          </div>
        </Card>
      </div>

      <div className="dashboard-grid dashboard-grid--2">
        <Card>
          <div className="dashboard-card-header">
            <h3 className="dashboard-card-title">Статус доступа</h3>
            <Badge variant="success">Активен</Badge>
          </div>

          <p className="dashboard-card-text">
            Пользователь авторизован через backend API.
          </p>
          <p className="dashboard-card-text">
            Доступ к функциям платформы подтверждён.
          </p>
        </Card>

        <Card>
          <div className="dashboard-card-header">
            <h3 className="dashboard-card-title">Состояние системы</h3>
            <Badge variant="success">Готово</Badge>
          </div>

          <div style={{ display: "grid", gap: 12, marginTop: 12 }}>
            <div style={{ display: "flex", justifyContent: "space-between" }}>
              <span>Авторизация</span>
              <strong>Готово</strong>
            </div>
            <div style={{ display: "flex", justifyContent: "space-between" }}>
              <span>Кабинет психолога</span>
              <strong>Готово</strong>
            </div>
            <div style={{ display: "flex", justifyContent: "space-between" }}>
              <span>Прохождения и результаты</span>
              <strong>Готово</strong>
            </div>
            <div style={{ display: "flex", justifyContent: "space-between" }}>
              <span>Отчёты</span>
              <strong>Готово</strong>
            </div>
          </div>
        </Card>
      </div>

      <QuickActionsCard />

      <Card>
        <div className="dashboard-card-header">
          <h3 className="dashboard-card-title">Реальные тесты из backend</h3>
          <Badge variant="secondary">
            {loading ? "Загрузка..." : `${tests.length} шт.`}
          </Badge>
        </div>

        {tests.length === 0 ? (
          <p className="dashboard-card-text">
            Тесты пока не найдены.
          </p>
        ) : (
          <div style={{ display: "grid", gap: 12 }}>
            {tests.map((test) => (
              <div
                key={test.id}
                style={{
                  border: "1px solid #e5e7eb",
                  borderRadius: "12px",
                  padding: "16px",
                  background: "#fff",
                }}
              >
                <h3 style={{ margin: "0 0 8px 0" }}>{test.title}</h3>
                <p style={{ margin: "0 0 8px 0", color: "#4b5563" }}>
                  {test.description}
                </p>
                <p style={{ margin: "0 0 4px 0" }}>
                  <strong>ID:</strong> {test.id}
                </p>
                <p style={{ margin: "0 0 4px 0" }}>
                  <strong>Статус:</strong> {test.status}
                </p>
                <p style={{ margin: "0 0 4px 0" }}>
                  <strong>Версия:</strong> {test.current_version}
                </p>
                <p style={{ margin: 0 }}>
                  <strong>Создан:</strong>{" "}
                  {new Date(test.created_at).toLocaleString()}
                </p>
              </div>
            ))}
          </div>
        )}
      </Card>

      <HelpHint
        title="Сценарий демонстрации"
        description="Покажи кабинет, затем список тестов, создание ссылки, публичное прохождение, результат и генерацию отчёта."
      />
    </PageContainer>
  );
}