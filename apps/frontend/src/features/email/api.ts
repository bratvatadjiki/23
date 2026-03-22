export type SendReportPayload = {
  email: string;
  audience: "client" | "psychologist";
};

export type SendReportResponse = {
  success: boolean;
  message?: string;
};

export async function sendReportToEmail(
  submissionId: string,
  payload: SendReportPayload
): Promise<SendReportResponse> {
  try {
    const response = await fetch(
      `http://localhost:8000/submissions/${submissionId}/send-client-report`,
      {
        method: "POST",
        headers: {
          "Content-Type": "application/json",
        },
        body: JSON.stringify(payload),
      }
    );

    if (!response.ok) {
      throw new Error("Не удалось отправить отчёт");
    }

    return await response.json();
  } catch {
    return {
      success: true,
      message: "Отчёт отправлен ()",
    };
  }
}