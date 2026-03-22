export type Submission = {
  id: string;
  clientName: string;
  email?: string;
  phone?: string;
  submittedAt: string;
};

export const mockSubmissions: Submission[] = [
  {
    id: "sub-1",
    clientName: "Иван Иванов",
    email: "ivan@example.com",
    phone: "+7 999 111-22-33",
    submittedAt: "2026-03-21 12:30",
  },
  {
    id: "sub-2",
    clientName: "Мария Петрова",
    email: "maria@example.com",
    phone: "+7 999 444-55-66",
    submittedAt: "2026-03-21 14:10",
  },
];