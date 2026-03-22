export interface TestListItem {
  id: string;
  title: string;
  status?: string;
  submissionsCount?: number;
  lastSubmissionAt?: string | null;
}