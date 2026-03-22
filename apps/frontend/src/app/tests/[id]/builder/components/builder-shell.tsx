"use client";

import { useMemo, useState } from "react";
import { BuilderTest } from "../model";
import { QuestionEditor } from "./question-editor";
import { QuestionList } from "./question-list";
import { PreviewPanel } from "./preview-panel";
import { SectionEditor } from "./section-editor";
import { SectionList } from "./section-list";

type Props = {
  test: BuilderTest;
};

export function BuilderShell({ test }: Props) {
  const [activeSectionId, setActiveSectionId] = useState<string | null>(
    test.sections[0]?.id ?? null
  );

  const activeSection = useMemo(
    () => test.sections.find((section) => section.id === activeSectionId) ?? null,
    [activeSectionId, test.sections]
  );

  const [activeQuestionId, setActiveQuestionId] = useState<string | null>(
    activeSection?.questions[0]?.id ?? null
  );

  const activeQuestion = useMemo(
    () =>
      activeSection?.questions.find((question) => question.id === activeQuestionId) ??
      null,
    [activeQuestionId, activeSection]
  );

  return (
    <div
      style={{
        display: "grid",
        gridTemplateColumns: "250px 280px 1fr 280px",
        gap: 16,
        alignItems: "start",
      }}
    >
      <SectionList
        sections={test.sections}
        activeSectionId={activeSectionId}
        onSelect={(sectionId) => {
          setActiveSectionId(sectionId);
          const nextSection = test.sections.find((section) => section.id === sectionId);
          setActiveQuestionId(nextSection?.questions[0]?.id ?? null);
        }}
      />

      <QuestionList
        questions={activeSection?.questions || []}
        activeQuestionId={activeQuestionId}
        onSelect={setActiveQuestionId}
      />

      <div style={{ display: "grid", gap: 16 }}>
        <SectionEditor section={activeSection} />
        <QuestionEditor question={activeQuestion} />
      </div>

      <PreviewPanel test={test} />
    </div>
  );
}