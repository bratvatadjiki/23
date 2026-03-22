export const REPORT_BLOCK_TYPES = [
  "title",
  "client_info",
  "answers_table",
  "metrics_table",
  "chart",
  "interpretation",
] as const;

export type ReportBlockType = (typeof REPORT_BLOCK_TYPES)[number];