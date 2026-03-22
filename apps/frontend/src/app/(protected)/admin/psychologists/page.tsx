import { PageContainer } from "@/components/common/page-container";
import { PageTitle } from "@/components/common/page-title";
import { SectionHeader } from "@/components/common/section-header";
import { CreatePsychologistButton } from "@/features/admin/components/create-psychologist-button";
import { PsychologistsTable } from "@/features/admin/components/psychologists-table";
import { Card } from "@/components/ui/card";

const mockPsychologists = [
  {
    id: "1",
    fullName: "Иван Петров",
    email: "ivan@test.ru",
    accessUntil: "2026-05-01",
    status: "active" as const,
  },
  {
    id: "2",
    fullName: "Мария Смирнова",
    email: "maria@test.ru",
    accessUntil: "2026-04-15",
    status: "blocked" as const,
  },
  {
    id: "3",
    fullName: "Алексей Волков",
    email: "alex@test.ru",
    accessUntil: "2026-03-01",
    status: "expired" as const,
  },
];

export default function PsychologistsPage() {
  return (
    <PageContainer>
      <PageTitle
        title="Психологи"
        subtitle="Управление аккаунтами психологов"
        actions={<CreatePsychologistButton />}
      />

      <Card>
        <SectionHeader
          title="Список психологов"
          subtitle="Проверяй статус, срок доступа и переходи к управлению"
        />

        <PsychologistsTable items={mockPsychologists} />
      </Card>
    </PageContainer>
  );
}