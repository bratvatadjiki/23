"use client";

import Link from "next/link";
import { Button } from "@/components/ui/button";

interface SubmissionTopActionsProps {
  testId: string;
}

export function SubmissionTopActions({ testId }: SubmissionTopActionsProps) {
  return (
    <div className="submission-top-actions">
      <Link href={`/tests/${testId}/submissions`} className="submission-top-actions__link">
        ← Назад к прохождениям
      </Link>

      <div className="submission-top-actions__buttons">
        <Button>Обновить</Button>
        <Button>Сформировать отчёт</Button>
      </div>
    </div>
  );
}