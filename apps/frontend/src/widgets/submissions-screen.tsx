"use client";

import { useEffect, useState } from "react";
import { getSubmissions } from "@/features/submissions/api";
import { Submission } from "@/features/submissions/model";
import { SubmissionsTable } from "@/features/submissions/components/submissions-table";
import { PageTitle } from "@/shared/ui/page-title";
import { SectionCard } from "@/shared/ui/section-card";
import { LoadingBlock } from "@/shared/ui/loading-block";

type Props = {
  testId: string;
};

export function SubmissionsScreen({ testId }: Props) {
  const [submissions, setSubmissions] = useState<Submission[]>([]);
  const [loading, setLoading] = useState(true);

  async function load() {
    const data = await getSubmissions(testId);
    setSubmissions(data);
    setLoading(false);
  }

  useEffect(() => {
    load();
  }, [testId]);

  if (loading) {
    return <LoadingBlock />;
  }

  return (
    <main style={{ maxWidth: 1200, margin: "0 auto", padding: 24 }}>
      <PageTitle
        title="Результаты теста"
        subtitle="Клиенты, даты прохождения и действия с отчётами"
      />

      <SectionCard>
        <SubmissionsTable submissions={submissions} onRefresh={load} />
      </SectionCard>
    </main>
  );
}