import { mockTemplates, ReportTemplate } from "./model";

export async function getReportTemplates(
  testId: string
): Promise<ReportTemplate[]> {
  void testId;
  return mockTemplates;
}