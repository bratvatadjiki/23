export type PsychologistCard = {
  slug: string;
  fullName: string;
  photoUrl?: string;
  about: string;
};

export const mockPsychologistCard: PsychologistCard = {
  slug: "demo-psychologist",
  fullName: "Анна Петрова",
  photoUrl: "",
  about:
    "Психолог-профориентолог. Помогаю подросткам и взрослым лучше понять свои сильные стороны, интересы и профессиональные склонности.",
};