export type UserRole = "admin" | "psychologist";

export interface User {
  id: string;
  email: string;
  role: UserRole;
  fullName?: string;
  isBlocked?: boolean;
  accessUntil?: string | null;
}