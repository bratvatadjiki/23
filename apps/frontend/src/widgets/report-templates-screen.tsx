"use client";

import { useEffect, useMemo, useState } from "react";
import { getReportTemplates } from "@/features/reports/api";
import { ReportBlock, ReportTemplate } from "@/features/reports/model";
import { BlockLibrary } from "@/features/reports/components/block-library";
import { BlockSettings } from "@/features/reports/components/block-settings";
import { TemplateCanvas } from "@/features/reports/components/template-canvas";
import { TemplateList } from "@/features/reports/components/template-list";
import { TemplatePreview } from "@/features/reports/components/template-preview";
import { LoadingBlock } from "@/shared/ui/loading-block";
import { PageTitle } from "@/shared/ui/page-title";
import { ReportBlockType } from "@/shared/constants/report-block-types";

type Props = {
  testId: string;
};

function createBlock(type: ReportBlockType): ReportBlock {
  return {
    id: crypto.randomUUID(),
    type,
    title: `Новый блок: ${type}`,
  };
}

export function ReportTemplatesScreen({ testId }: Props) {
  const [templates, setTemplates] = useState<ReportTemplate[]>([]);
  const [activeId, setActiveId] = useState<string | null>(null);
  const [activeBlockId, setActiveBlockId] = useState<string | null>(null);
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    async function load() {
      const data = await getReportTemplates(testId);
      setTemplates(data);
      setActiveId(data[0]?.id ?? null);
      setActiveBlockId(data[0]?.blocks[0]?.id ?? null);
      setLoading(false);
    }

    load();
  }, [testId]);

  const activeTemplate = useMemo(
    () => templates.find((item) => item.id === activeId) ?? null,
    [templates, activeId]
  );

  const activeBlock = useMemo(
    () => activeTemplate?.blocks.find((block) => block.id === activeBlockId) ?? null,
    [activeTemplate, activeBlockId]
  );

  function updateActiveTemplate(
    updater: (template: ReportTemplate) => ReportTemplate
  ) {
    setTemplates((prev) =>
      prev.map((template) =>
        template.id === activeId ? updater(template) : template
      )
    );
  }

  function handleAddBlock(type: ReportBlockType) {
    const newBlock = createBlock(type);

    updateActiveTemplate((template) => ({
      ...template,
      blocks: [...template.blocks, newBlock],
    }));

    setActiveBlockId(newBlock.id);
  }

  function handleDeleteBlock(blockId: string) {
    updateActiveTemplate((template) => ({
      ...template,
      blocks: template.blocks.filter((block) => block.id !== blockId),
    }));

    if (activeBlockId === blockId) {
      setActiveBlockId(null);
    }
  }

  function handleRenameBlock(title: string) {
    updateActiveTemplate((template) => ({
      ...template,
      blocks: template.blocks.map((block) =>
        block.id === activeBlockId ? { ...block, title } : block
      ),
    }));
  }

  if (loading) {
    return <LoadingBlock />;
  }

  return (
    <main style={{ padding: 24 }}>
      <PageTitle
        title="Шаблоны отчётов"
        subtitle="Клиентские и технические шаблоны для результатов"
      />

      <div
        style={{
          display: "grid",
          gridTemplateColumns: "260px 220px 1fr 300px",
          gap: 16,
          alignItems: "start",
        }}
      >
        <TemplateList
          templates={templates}
          activeId={activeId}
          onSelect={(id) => {
            setActiveId(id);
            const nextTemplate = templates.find((item) => item.id === id);
            setActiveBlockId(nextTemplate?.blocks[0]?.id ?? null);
          }}
        />

        <BlockLibrary onAddBlock={handleAddBlock} />

        <TemplateCanvas
          template={activeTemplate}
          activeBlockId={activeBlockId}
          onSelectBlock={setActiveBlockId}
          onDeleteBlock={handleDeleteBlock}
        />

        <div style={{ display: "grid", gap: 16 }}>
          <BlockSettings block={activeBlock} onRename={handleRenameBlock} />
          <TemplatePreview template={activeTemplate} />
        </div>
      </div>
    </main>
  );
}