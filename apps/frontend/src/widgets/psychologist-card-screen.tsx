"use client";

import { useEffect, useState } from "react";
import { getPsychologistCard } from "@/features/psychologist-card/api";
import { PsychologistCard } from "@/features/psychologist-card/model";
import { PsychologistCardView } from "@/features/psychologist-card/components/psychologist-card-view";
import { LoadingBlock } from "@/shared/ui/loading-block";
import { PageTitle } from "@/shared/ui/page-title";

type Props = {
  slug: string;
};

export function PsychologistCardScreen({ slug }: Props) {
  const [card, setCard] = useState<PsychologistCard | null>(null);

  useEffect(() => {
    getPsychologistCard(slug).then(setCard);
  }, [slug]);

  if (!card) {
    return <LoadingBlock />;
  }

  return (
    <main
      style={{
        maxWidth: 920,
        margin: "0 auto",
        padding: "32px 16px 64px",
      }}
    >
      <PageTitle
        title="Публичная визитка психолога"
        subtitle="Страница, которую можно открыть по QR-коду"
      />

      <PsychologistCardView card={card} />
    </main>
  );
}