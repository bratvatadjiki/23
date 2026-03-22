export const endpoints = {
  publicTest: (token: string) => `/api/v1/public/links/${token}`,
submitPublicTest: (token: string) => `/api/v1/public/links/${token}/submit`,
  psychologistCard: (slug: string) => `/psychologist/public/${slug}`,

  testBuilder: (id: string) => `/tests/${id}`,
  distributionLinks: (id: string) => `/tests/${id}/links`,
  reportTemplates: (id: string) => `/tests/${id}/report-templates`,
};