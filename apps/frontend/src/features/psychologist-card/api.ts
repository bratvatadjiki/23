import { apiGet } from "@/shared/api/client";
import { endpoints } from "@/shared/api/endpoints";
import { mockPsychologistCard, PsychologistCard } from "./model";

export async function getPsychologistCard(
  slug: string
): Promise<PsychologistCard> {
  try {
    return await apiGet<PsychologistCard>(endpoints.psychologistCard(slug));
  } catch {
    return {
      ...mockPsychologistCard,
      slug,
    };
  }
}