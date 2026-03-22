import { Card } from "@/components/ui/card";

interface ProfileSummaryCardProps {
  fullName: string;
  email: string;
  phone: string;
  accessUntil: string;
}

export function ProfileSummaryCard({
  fullName,
  email,
  phone,
  accessUntil,
}: ProfileSummaryCardProps) {
  return (
    <Card>
      <div className="profile-summary">
        <div className="profile-summary__avatar">П</div>

        <div className="profile-summary__info">
          <h3 className="profile-summary__name">{fullName}</h3>
          <p className="profile-summary__text">{email}</p>
          <p className="profile-summary__text">{phone}</p>
          <p className="profile-summary__text">
            Доступ активен до <strong>{accessUntil}</strong>
          </p>
        </div>
      </div>
    </Card>
  );
}