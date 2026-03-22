import Link from "next/link";
import { PageContainer } from "@/components/common/page-container";
import { PageTitle } from "@/components/common/page-title";
import { TestSummaryCard } from "@/features/tests/components/test-summary-card";
import { Table } from "@/components/ui/table";
import { HelpHint } from "@/components/common/help-hint";

const mockSubmissions = [
  {
    id: "1",
    fullName: "Александр Орлов",
    submittedAt: "2026-03-21 14:30",
    source: "Школа-234",
  },
  {
    id: "2",
    fullName: "Екатерина Соколова",
    submittedAt: "2026-03-21 15:05",
    source: "Школа-234",
  },
  {
    id: "3",
    fullName: "Дмитрий Лебедев",
    submittedAt: "2026-03-20 18:12",
    source: "Март 2026",
  },
];

export default function TestDetailsPage() {
  const testId = "1";

  return (
    <PageContainer>
      <PageTitle
        title="Тест профориентации"
        subtitle="Карточка теста и последние прохождения"
      />

      <div className="inner-nav">
        <Link
          href={`/tests/${testId}`}
          className="inner-nav__link inner-nav__link--active"
        >
          Обзор
        </Link>
        <Link
          href={`/tests/${testId}/submissions`}
          className="inner-nav__link"
        >
          Прохождения
        </Link>
      </div>

      <TestSummaryCard
        title="Тест профориентации"
        status="published"
        submissionsCount={12}
        lastSubmissionAt="2026-03-21"
      />

      <Table
        headers={["ФИО", "Дата прохождения", "Источник ссылки", "Действия"]}
      >
        {mockSubmissions.map((submission) => (
          <tr key={submission.id}>
            <td>{submission.fullName}</td>
            <td>{submission.submittedAt}</td>
            <td>{submission.source}</td>
            <td>
              <div className="table-actions">
                <Link
                  href={`/tests/${testId}/submissions`}
                  className="table-link-button"
                >
                  Смотреть все
                </Link>
                <button className="table-link-button">
                  Сформировать отчёт
                </button>
              </div>
            </td>
          </tr>
        ))}
      </Table>

      <HelpHint
        title="Следующий шаг"
        description="Отсюда на демо удобно перейти в раздел “Прохождения”, а затем открыть карточку конкретного клиента."
      />
    </PageContainer>
  );
}