"use client";

import { useEffect, useState } from "react";
import {
  createDistributionLink,
  deleteDistributionLink,
  getDistributionLinks,
  updateDistributionLink,
} from "@/features/distribution-links/api";
import { DistributionLink } from "@/features/distribution-links/model";
import { CreateLinkForm } from "@/features/distribution-links/components/create-link-form";
import { LinksTable } from "@/features/distribution-links/components/links-table";
import { PageTitle } from "@/shared/ui/page-title";
import { SectionCard } from "@/shared/ui/section-card";

type Props = {
  testId: string;
};

export function LinksScreen({ testId }: Props) {
  const [links, setLinks] = useState<DistributionLink[]>([]);

  useEffect(() => {
    getDistributionLinks(testId).then(setLinks);
  }, [testId]);

  async function refresh() {
    const data = await getDistributionLinks(testId);
    setLinks(data);
  }

  async function handleCreate(payload: {
    title: string;
    maxUses?: number | null;
  }) {
    await createDistributionLink(testId, payload);
    await refresh();
  }

  async function handleRename(linkId: string, nextTitle: string) {
    await updateDistributionLink(linkId, { title: nextTitle });
    await refresh();
  }

  async function handleToggle(linkId: string, nextIsActive: boolean) {
    await updateDistributionLink(linkId, { isActive: nextIsActive });
    await refresh();
  }

  async function handleDelete(linkId: string) {
    const confirmed = window.confirm("Удалить ссылку?");
    if (!confirmed) return;

    await deleteDistributionLink(linkId);
    await refresh();
  }

  return (
    <main style={{ maxWidth: 1000, margin: "0 auto", padding: 24 }}>
      <PageTitle
        title="Ссылки на тест"
        subtitle="Создавайте отдельные ссылки для школ, групп и кампаний"
      />

      <SectionCard>
        <CreateLinkForm onCreate={handleCreate} />
      </SectionCard>

      <div style={{ height: 20 }} />

      <SectionCard>
        <LinksTable
          links={links}
          onRename={handleRename}
          onToggle={handleToggle}
          onDelete={handleDelete}
        />
      </SectionCard>
    </main>
  );
}