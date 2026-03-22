import { mockSubmissions, Submission } from "./model";

export async function getSubmissions(testId: string): Promise<Submission[]> {
  void testId;
  return mockSubmissions;
}