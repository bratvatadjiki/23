"use client";

import { useState } from "react";
import { PageContainer } from "@/components/common/page-container";
import { PageTitle } from "@/components/common/page-title";
import { SectionHeader } from "@/components/common/section-header";
import { RefreshSubmissionsButton } from "@/features/submissions/components/refresh-submissions-button";
import { SubmissionsTable } from "@/features/submissions/components/submissions-table";
import { SubmissionsToolbar } from "@/features/submissions/components/submissions-toolbar";
import {
  SubmissionListItem,
  useSubmissionsFilters,
} from "@/features/submissions/hooks/use-submissions-filters";
import { Card } from "@/components/ui/card";

const initialMockSubmissions: SubmissionListItem[] = [
  {
    id: "1",
    fullName: "Александр Орлов",
    submittedAt: "2026-03-21 14:30",
    source: "Школа-234",
    phone: "+7 (999) 111-11-11",
    email: "alex@test.ru",
  },
  {
    id: "2",
    fullName: "Екатерина Соколова",
    submittedAt: "2026-03-21 15:05",
    source: "Школа-234",
    phone: "+7 (999) 222-22-22",
    email: "kate@test.ru",
  },
  {
    id: "3",
    fullName: "Дмитрий Лебедев",
    submittedAt: "2026-03-20 18:12",
    source: "Март 2026",
    phone: "+7 (999) 333-33-33",
    email: "dmitry@test.ru",
  },
  {
    id: "4",
    fullName: "Мария Волкова",
    submittedAt: "2026-03-19 12:20",
    source: "Ярмарка профессий",
    phone: "+7 (999) 444-44-44",
    email: "maria@test.ru",
  },
];

export default function TestSubmissionsPage() {
  const testId = "1";
  const [items, setItems] = useState(initialMockSubmissions);

  const {
    query,
    setQuery,
    sourceFilter,
    setSourceFilter,
    sources,
    filteredItems,
  } = useSubmissionsFilters(items);

  function handleRefresh() {
    setItems([...initialMockSubmissions]);
  }

  return (
    <PageContainer>
      <PageTitle
        title="Прохождения теста"
        subtitle="Список клиентов, прошедших конкретный тест"
        actions={<RefreshSubmissionsButton onRefresh={handleRefresh} />}
      />

      <Card>
        <SectionHeader
          title="Фильтры и поиск"
          subtitle="Быстро находи нужный результат по ФИО, email, телефону или источнику"
        />

        <SubmissionsToolbar
          query={query}
          onQueryChange={setQuery}
          sourceFilter={sourceFilter}
          onSourceFilterChange={setSourceFilter}
          sources={sources}
          resultsCount={filteredItems.length}
        />
      </Card>

      <Card>
        <SectionHeader
          title="Результаты прохождений"
          subtitle="Переходи к результату клиента и запускай действия по отчётам"
        />

        <SubmissionsTable testId={testId} items={filteredItems} />
      </Card>
    </PageContainer>
  );
}