"use client";

import { useState } from "react";
import { sendReportToEmail } from "../api";

type Props = {
  submissionId: string;
  email: string;
  audience: "client" | "psychologist";
};

export function SendReportButton({
  submissionId,
  email,
  audience,
}: Props) {
  const [loading, setLoading] = useState(false);

  async function handleClick() {
    if (!email.trim()) {
      alert("Укажите email");
      return;
    }

    try {
      setLoading(true);

      const result = await sendReportToEmail(submissionId, {
        email,
        audience,
      });

      alert(result.message || "Отчёт отправлен");
    } catch (error) {
      console.error(error);
      alert("Ошибка отправки отчёта");
    } finally {
      setLoading(false);
    }
  }

  return (
    <button
      type="button"
      onClick={handleClick}
      disabled={loading}
      style={{
        padding: "10px 14px",
        borderRadius: 10,
        border: "none",
        background: loading ? "#93c5fd" : "#2563eb",
        color: "#fff",
        cursor: loading ? "not-allowed" : "pointer",
      }}
    >
      {loading ? "Отправка..." : "Отправить на email"}
    </button>
  );
}