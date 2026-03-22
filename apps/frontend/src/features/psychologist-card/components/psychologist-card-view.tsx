import { PsychologistCard } from "../model";
import { PsychologistAvatar } from "./psychologist-avatar";
import { PsychologistBio } from "./psychologist-bio";

type Props = {
  card: PsychologistCard;
};

export function PsychologistCardView({ card }: Props) {
  return (
    <div
      style={{
        display: "grid",
        gap: 24,
        background: "#f9fafb",
        borderRadius: 24,
        padding: 32,
        border: "1px solid #e5e7eb",
      }}
    >
      <div
        style={{
          display: "grid",
          justifyItems: "center",
          gap: 16,
          textAlign: "center",
        }}
      >
        <PsychologistAvatar
          photoUrl={card.photoUrl}
          fullName={card.fullName}
        />

        <div>
          <h1 style={{ fontSize: 32, marginBottom: 8 }}>{card.fullName}</h1>
          <p style={{ margin: 0, color: "#6b7280" }}>
            Психолог / профориентолог
          </p>
        </div>
      </div>

      <PsychologistBio about={card.about} />
    </div>
  );
}