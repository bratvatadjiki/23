import { DistributionLink, mockLinks } from "./model";

let inMemoryLinks: DistributionLink[] = [...mockLinks];

export async function getDistributionLinks(
  testId: string
): Promise<DistributionLink[]> {
  void testId;
  return inMemoryLinks;
}

export async function createDistributionLink(
  testId: string,
  payload: { title: string; maxUses?: number | null }
): Promise<DistributionLink> {
  void testId;

  const created: DistributionLink = {
    id: crypto.randomUUID(),
    title: payload.title,
    token: Math.random().toString(36).slice(2),
    isActive: true,
    maxUses: payload.maxUses ?? null,
    currentUses: 0,
  };

  inMemoryLinks = [created, ...inMemoryLinks];
  return created;
}

export async function updateDistributionLink(
  linkId: string,
  payload: Partial<Pick<DistributionLink, "title" | "isActive">>
): Promise<DistributionLink | null> {
  let updated: DistributionLink | null = null;

  inMemoryLinks = inMemoryLinks.map((link) => {
    if (link.id !== linkId) return link;

    updated = {
      ...link,
      ...payload,
    };

    return updated;
  });

  return updated;
}

export async function deleteDistributionLink(linkId: string): Promise<boolean> {
  const before = inMemoryLinks.length;
  inMemoryLinks = inMemoryLinks.filter((link) => link.id !== linkId);
  return inMemoryLinks.length < before;
}