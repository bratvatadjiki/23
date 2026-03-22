import { PageContainer } from "@/components/common/page-container";
import { PageTitle } from "@/components/common/page-title";
import { Card } from "@/components/ui/card";
import { ProfileSummaryCard } from "@/features/profile/components/profile-summary-card";
import { PublicCardPreview } from "@/features/profile/components/public-card-preview";
import { ProfileNextStepsCard } from "@/features/profile/components/profile-next-steps-card";

export default function ProfilePage() {
  return (
    <PageContainer>
      <PageTitle
        title="Профиль"
        subtitle="Данные психолога и настройки публичной карточки"
      />

      <div className="profile-grid">
        <ProfileSummaryCard
          fullName="Тест психолог"
          email="psychologist@test.local"
          phone="+7 (999) 123-45-67"
          accessUntil="31.12.2026"
        />

        <Card>
          <div className="profile-form-preview">
            <h3 className="profile-form-preview__title">О себе</h3>
            <p className="profile-form-preview__text">
              Психолог-профориентолог. Работаю с подростками, студентами и
              взрослыми, помогая определить профессиональные интересы, сильные
              стороны и возможные траектории развития.
            </p>
          </div>
        </Card>
      </div>

      <div className="profile-grid">
        <div>
          <h3 className="section-title">Предпросмотр публичной визитки</h3>

          <PublicCardPreview
            fullName="Тест психолог"
            description="Психолог-профориентолог. Помогаю подросткам и взрослым определить сильные стороны, профессиональные интересы и подходящие траектории развития."
          />
        </div>

        <ProfileNextStepsCard />
      </div>
    </PageContainer>
  );
}