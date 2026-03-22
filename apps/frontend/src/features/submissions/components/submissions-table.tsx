import { Submission } from "../model";
import { ReportActions } from "./report-actions";

type Props = {
  submissions: Submission[];
  onRefresh: () => void;
};

export function SubmissionsTable({ submissions, onRefresh }: Props) {
  return (
    <div style={{ display: "grid", gap: 16 }}>
      <div style={{ display: "flex", justifyContent: "space-between" }}>
        <h2 style={{ margin: 0 }}>Результаты теста</h2>
        <button type="button" onClick={onRefresh}>
          Обновить
        </button>
      </div>

      <table style={{ width: "100%", borderCollapse: "collapse" }}>
        <thead>
          <tr>
            <th align="left">Имя клиента</th>
            <th align="left">Дата заполнения</th>
            <th align="left">Действия</th>
          </tr>
        </thead>
        <tbody>
          {submissions.map((item) => (
            <tr key={item.id} style={{ borderTop: "1px solid #e5e7eb" }}>
              <td style={{ padding: "12px 8px" }}>
                <div style={{ fontWeight: 600 }}>{item.clientName}</div>
                <div style={{ fontSize: 12, color: "#6b7280" }}>
                  {item.email || ""}
                </div>
              </td>
              <td style={{ padding: "12px 8px" }}>{item.submittedAt}</td>
              <td style={{ padding: "12px 8px" }}>
                <ReportActions submissionId={item.id} />
              </td>
            </tr>
          ))}
        </tbody>
      </table>
    </div>
  );
}