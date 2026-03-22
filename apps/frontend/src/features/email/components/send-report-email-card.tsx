"use client";

import { useState } from "react";
import { Card } from "@/components/ui/card";
import { Button } from "@/components/ui/button";
import { Input } from "@/components/ui/input";

export function SendReportEmailCard() {
  const [email, setEmail] = useState("alex@test.ru");
  const [message, setMessage] = useState("");

  function handleSend() {
    if (!email.trim()) {
      setMessage("Укажи email для отправки");
      return;
    }

    setMessage("Письмо с отчётом отправлено (mock).");
  }

  return (
    <Card>
      <div className="submission-section-card">
        <h3 className="submission-section-card__title">
          Отправка отчёта на email
        </h3>

        <div className="email-report-card">
          <div className="email-report-card__field">
            <label className="email-report-card__label">Email клиента</label>
            <Input
              placeholder="Введите email"
              value={email}
              onChange={(e) => setEmail(e.target.value)}
            />
          </div>

          <Button onClick={handleSend}>Отправить отчёт</Button>

          {message ? (
            <div className="email-report-card__message">{message}</div>
          ) : null}
        </div>
      </div>
    </Card>
  );
}