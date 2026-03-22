"use client";

import { useEffect, useState } from "react";
import { Card } from "@/components/ui/card";
import { Badge } from "@/components/ui/badge";
import { PageContainer } from "@/components/common/page-container";
import { PageTitle } from "@/components/common/page-title";

type TestItem = {
  id: string;
  title: string;
  description: string;
  status: string;
  current_version: number;
  is_deleted: boolean;
  created_at: string;
  updated_at: string;
};

type CreatedLink = {
  id: string;
  test_id: string;
  title: string;
  token: string;
  public_url: string;
  is_active?: boolean;
  expires_at?: string | null;
};

export default function TestsPage() {
  const [tests, setTests] = useState<TestItem[]>([]);
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState("");
  const [result, setResult] = useState("");
  const [createdLink, setCreatedLink] = useState<CreatedLink | null>(null);

  const loadTests = async () => {
    try {
      setLoading(true);
      setError("");

      const token = localStorage.getItem("token");

      const res = await fetch("http://localhost:8000/api/v1/tests", {
        headers: {
          Authorization: `Bearer ${token}`,
        },
      });

      if (!res.ok) {
        const text = await res.text();
        throw new Error(text || "Ошибка загрузки тестов");
      }

      const data = await res.json();
      setTests(data);
    } catch (e) {
      if (e instanceof Error) {
        setError(e.message);
      } else {
        setError("Не удалось загрузить тесты");
      }
    } finally {
      setLoading(false);
    }
  };

  const createLink = async (testId: string) => {
    try {
      setResult("");
      setCreatedLink(null);

      const token = localStorage.getItem("token");

      await fetch(`http://localhost:8000/api/v1/tests/${testId}/links`, {
        method: "POST",
        headers: {
          "Content-Type": "application/json",
          Authorization: `Bearer ${token}`,
        },
        body: JSON.stringify({
          title: "Ссылка из frontend",
          max_uses: null,
          expires_at: null,
        }),
      });

      const listRes = await fetch(
        `http://localhost:8000/api/v1/tests/${testId}/links`,
        {
          headers: {
            Authorization: `Bearer ${token}`,
          },
        }
      );

      if (!listRes.ok) {
        const text = await listRes.text();
        throw new Error(text || "Ошибка получения ссылок");
      }

      const links = await listRes.json();

      if (!Array.isArray(links) || links.length === 0) {
        throw new Error("Ссылки не найдены");
      }

      const now = Date.now();
      const validLinks = links.filter((link: CreatedLink) => {
        if (link.is_active === false) return false;
        if (!link.expires_at) return true;
        return new Date(link.expires_at).getTime() > now;
      });

      if (validLinks.length === 0) {
        throw new Error("Нет активных ссылок");
      }

      const latestLink = validLinks[validLinks.length - 1];

      setCreatedLink(latestLink);
      setResult("Ссылка успешно создана");
    } catch (e) {
      if (e instanceof Error) {
        setResult(e.message);
      } else {
        setResult("Ошибка создания ссылки");
      }
      console.error(e);
    }
  };

  const copyLink = async () => {
    if (!createdLink?.public_url) return;

    try {
      await navigator.clipboard.writeText(createdLink.public_url);
      setResult("Ссылка скопирована");
    } catch {
      setResult("Не удалось скопировать ссылку");
    }
  };

  useEffect(() => {
    loadTests();
  }, []);

  return (
    <PageContainer>
      <PageTitle
        title="Тесты"
        subtitle="Управление тестами и публичными ссылками"
      />

      <Card>
        <div
          style={{
            display: "flex",
            gap: 12,
            alignItems: "center",
            justifyContent: "space-between",
            marginBottom: 16,
            flexWrap: "wrap",
          }}
        >
          <button
            onClick={loadTests}
            style={{
              padding: "12px 16px",
              borderRadius: "10px",
              background: "#2563eb",
              color: "#fff",
              border: "none",
              cursor: "pointer",
            }}
          >
            Обновить список
          </button>

          <Badge variant="secondary">
            {loading ? "Загрузка..." : `Всего тестов: ${tests.length}`}
          </Badge>
        </div>

        {error && <p style={{ color: "red" }}>{error}</p>}

        {!loading && !error && tests.length === 0 && (
          <p>Тесты не найдены.</p>
        )}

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
              <div
                style={{
                  display: "flex",
                  justifyContent: "space-between",
                  alignItems: "flex-start",
                  gap: 12,
                  marginBottom: 8,
                  flexWrap: "wrap",
                }}
              >
                <div>
                  <h3 style={{ margin: "0 0 8px 0" }}>{test.title}</h3>
                  <p style={{ margin: 0, color: "#4b5563" }}>
                    {test.description}
                  </p>
                </div>

                <Badge variant="secondary">{test.status}</Badge>
              </div>

              <p style={{ margin: "8px 0 4px 0" }}>
                <strong>ID:</strong> {test.id}
              </p>
              <p style={{ margin: "4px 0" }}>
                <strong>Версия:</strong> {test.current_version}
              </p>
              <p style={{ margin: "4px 0 12px 0" }}>
                <strong>Обновлён:</strong>{" "}
                {new Date(test.updated_at).toLocaleString()}
              </p>

              <button
                onClick={() => createLink(test.id)}
                style={{
                  padding: "10px 14px",
                  borderRadius: "10px",
                  background: "#dc2626",
                  color: "#fff",
                  border: "none",
                  cursor: "pointer",
                }}
              >
                Создать публичную ссылку
              </button>
            </div>
          ))}
        </div>
      </Card>

      {createdLink && (
        <Card>
          <div className="dashboard-card-header">
            <h3 className="dashboard-card-title">Последняя созданная ссылка</h3>
            <Badge variant="success">Активна</Badge>
          </div>

          <p style={{ margin: "8px 0" }}>
            <strong>Название:</strong> {createdLink.title}
          </p>
          <p style={{ margin: "8px 0" }}>
            <strong>Token:</strong> {createdLink.token}
          </p>
          <p style={{ margin: "8px 0 16px 0", wordBreak: "break-all" }}>
            <strong>Public URL:</strong> {createdLink.public_url}
          </p>

          <div style={{ display: "flex", gap: 12, flexWrap: "wrap" }}>
            <a
              href={createdLink.public_url}
              target="_blank"
              rel="noreferrer"
              style={{
                padding: "12px 16px",
                borderRadius: "10px",
                background: "#2563eb",
                color: "#fff",
                textDecoration: "none",
              }}
            >
              Открыть ссылку
            </a>

            <button
              onClick={copyLink}
              style={{
                padding: "12px 16px",
                borderRadius: "10px",
                background: "#111827",
                color: "#fff",
                border: "none",
                cursor: "pointer",
              }}
            >
              Скопировать ссылку
            </button>
          </div>

          {result && (
            <p style={{ marginTop: 16, color: "#16a34a" }}>
              {result}
            </p>
          )}
        </Card>
      )}
    </PageContainer>
  );
}