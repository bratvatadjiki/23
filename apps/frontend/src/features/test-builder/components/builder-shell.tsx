"use client";

import { useMemo, useState } from "react";
import { BuilderQuestion, BuilderTest } from "../model";
import { QuestionEditor } from "./question-editor";
import { QuestionList } from "./question-list";
import { PreviewPanel } from "./preview-panel";
import { SectionEditor } from "./section-editor";
import { SectionList } from "./section-list";

type Props = {
  test: BuilderTest;
};

function createEmptyQuestion(): BuilderQuestion {
  return {
    id: crypto.randomUUID(),
    title: "Новый вопрос",
    type: "text",
    required: false,
    options: [],
  };
}

export function BuilderShell({ test: initialTest }: Props) {
  const [test, setTest] = useState<BuilderTest>(initialTest);

  const [activeSectionId, setActiveSectionId] = useState<string | null>(
    initialTest.sections[0]?.id ?? null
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

  function updateSectionTitle(title: string) {
    setTest((prev) => ({
      ...prev,
      sections: prev.sections.map((section) =>
        section.id === activeSectionId ? { ...section, title } : section
      ),
    }));
  }

  function updateQuestion(updater: (question: BuilderQuestion) => BuilderQuestion) {
    setTest((prev) => ({
      ...prev,
      sections: prev.sections.map((section) => {
        if (section.id !== activeSectionId) return section;

        return {
          ...section,
          questions: section.questions.map((question) =>
            question.id === activeQuestionId ? updater(question) : question
          ),
        };
      }),
    }));
  }

  function addSection() {
    const newSection = {
      id: crypto.randomUUID(),
      title: `Раздел ${test.sections.length + 1}`,
      questions: [createEmptyQuestion()],
    };

    setTest((prev) => ({
      ...prev,
      sections: [...prev.sections, newSection],
    }));

    setActiveSectionId(newSection.id);
    setActiveQuestionId(newSection.questions[0].id);
  }

  function addQuestion() {
    if (!activeSectionId) return;

    const newQuestion = createEmptyQuestion();

    setTest((prev) => ({
      ...prev,
      sections: prev.sections.map((section) =>
        section.id === activeSectionId
          ? {
              ...section,
              questions: [...section.questions, newQuestion],
            }
          : section
      ),
    }));

    setActiveQuestionId(newQuestion.id);
  }

  return (
    <div style={{ display: "grid", gap: 16 }}>
      <div
        style={{
          display: "flex",
          gap: 12,
          alignItems: "center",
          flexWrap: "wrap",
        }}
      >
        <input
          value={test.title}
          onChange={(e) =>
            setTest((prev) => ({
              ...prev,
              title: e.target.value,
            }))
          }
          style={{
            minWidth: 280,
            padding: "10px 12px",
            borderRadius: 10,
            border: "1px solid #d1d5db",
          }}
        />

        <button type="button" onClick={addSection}>
          + Добавить раздел
        </button>

        <button type="button" onClick={addQuestion} disabled={!activeSectionId}>
          + Добавить вопрос
        </button>
      </div>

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
          <SectionEditor
            section={activeSection}
            onChangeTitle={updateSectionTitle}
          />

          <QuestionEditor
            question={activeQuestion}
            onChangeTitle={(title) =>
              updateQuestion((question) => ({ ...question, title }))
            }
            onChangeType={(type) =>
              updateQuestion((question) => ({
                ...question,
                type,
                options:
                  type === "single_choice" || type === "multiple_choice"
                    ? question.options
                    : [],
              }))
            }
            onChangeRequired={(required) =>
              updateQuestion((question) => ({ ...question, required }))
            }
            onChangeOption={(optionId, field, value) =>
              updateQuestion((question) => ({
                ...question,
                options: question.options.map((option) =>
                  option.id === optionId ? { ...option, [field]: value } : option
                ),
              }))
            }
            onAddOption={() =>
              updateQuestion((question) => ({
                ...question,
                options: [
                  ...question.options,
                  {
                    id: crypto.randomUUID(),
                    label: "Новый вариант",
                    value: "new_option",
                  },
                ],
              }))
            }
          />
        </div>

        <PreviewPanel test={test} />
      </div>
    </div>
  );
}