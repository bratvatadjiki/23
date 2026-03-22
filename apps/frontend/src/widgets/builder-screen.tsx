"use client";

import { useEffect, useState } from "react";
import { getBuilderTest } from "@/features/test-builder/api";
import { BuilderTest } from "@/features/test-builder/model";
import { BuilderShell } from "@/features/test-builder/components/builder-shell";
import { LoadingBlock } from "@/shared/ui/loading-block";
import { PageTitle } from "@/shared/ui/page-title";

type Props = {
  testId: string;
};

export function BuilderScreen({ testId }: Props) {
  const [test, setTest] = useState<BuilderTest | null>(null);

  useEffect(() => {
    getBuilderTest(testId).then(setTest);
  }, [testId]);

  if (!test) {
    return <LoadingBlock />;
  }

  return (
    <main style={{ padding: 24 }}>
      <PageTitle
        title="Конструктор теста"
        subtitle="Секции, вопросы, варианты ответов и превью"
      />

      <BuilderShell test={test} />
    </main>
  );
}