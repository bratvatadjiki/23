export type DistributionLink = {
  id: string;
  title: string;
  token: string;
  isActive: boolean;
  maxUses?: number | null;
  currentUses: number;
};

export const mockLinks: DistributionLink[] = [
  {
    id: "1",
    title: "Школа-234",
    token: "school-234",
    isActive: true,
    maxUses: null,
    currentUses: 12,
  },
  {
    id: "2",
    title: "Ярмарка профессий",
    token: "career-fair",
    isActive: false,
    maxUses: 100,
    currentUses: 27,
  },
];