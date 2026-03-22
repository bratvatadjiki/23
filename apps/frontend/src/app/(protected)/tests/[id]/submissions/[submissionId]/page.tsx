import { Breadcrumbs } from "@/components/common/breadcrumbs";
import { PageContainer } from "@/components/common/page-container";
import { PageTitle } from "@/components/common/page-title";
import { SubmissionClientCard } from "@/features/submissions/components/submission-client-card";
import { SubmissionAnswersCard } from "@/features/submissions/components/submission-answers-card";
import { SubmissionMetricsCard } from "@/features/submissions/components/submission-metrics-card";
import { SubmissionInfoCard } from "@/features/submissions/components/submission-info-card";
import { SubmissionTopActions } from "@/features/submissions/components/submission-top-actions";
import { ReportActionsCard } from "@/features/reports/components/report-actions-card";
import { SendReportEmailCard } from "@/features/email/components/send-report-email-card";
import { HelpHint } from "@/components/common/help-hint";

const mockAnswers = [
  {
    question: "Что вам нравится больше всего?",
    answer: "Анализировать данные и искать закономерности",
  },
  {
    question: "Какой формат работы вам ближе?",
    answer: "Индивидуальная глубокая работа",
  },
  {
    question: "Как вы оцениваете склонность к коммуникации?",
    answer: "6 из 10",
  },
];

const mockMetrics = [
  {
    label: "Аналитическая направленность",
    value: "8.7 / 10",
    level: "high" as const,
  },
  {
    label: "Коммуникативность",
    value: "6.1 / 10",
    level: "medium" as const,
  },
  {
    label: "Предпринимательская склонность",
    value: "4.0 / 10",
    level: "low" as const,
  },
];

export default function SubmissionDetailsPage() {
  const testId = "1";

  return (
    <PageContainer>
      <Breadcrumbs
        items={[
          { label: "Тесты", href: "/tests" },
          { label: "Тест профориентации", href: `/tests/${testId}` },
          { label: "Прохождения", href: `/tests/${testId}/submissions` },
          { label: "Результат клиента" },
        ]}
      />

      <PageTitle
        title="Результат клиента"
        subtitle="Ответы, метрики и действия по отчётам"
      />

      <SubmissionTopActions testId={testId} />

      <div className="submission-layout">
        <SubmissionClientCard
          fullName="Александр Орлов"
          phone="+7 (999) 111-11-11"
          email="alex@test.ru"
          source="Школа-234"
          submittedAt="2026-03-21 14:30"
        />

        <SubmissionInfoCard
          submissionId="submission-1"
          testName="Тест профориентации"
          reportStatus="ready"
          sourceType="Публичная ссылка / Школа-234"
        />
      </div>

      <div className="submission-layout">
        <ReportActionsCard />
        <SendReportEmailCard />
      </div>

      <SubmissionAnswersCard items={mockAnswers} />
      <SubmissionMetricsCard items={mockMetrics} />

      <HelpHint
        title="Что показать на защите"
        description="На этой странице покажи данные клиента, ответы, метрики, варианты отчётов и отправку результата на email."
      />
    </PageContainer>
  );
}