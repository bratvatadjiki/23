import { apiGet, apiPost } from "./client";
import { endpoints } from "./endpoints";

type LoginPayload = {
  email: string;
  password: string;
};

type LoginResponse = {
  access_token: string;
  token_type: string;
};

type CurrentUser = {
  id: string;
  email: string;
  full_name: string;
  phone: string;
  role: string;
  is_active: boolean;
  is_blocked: boolean;
  created_at: string;
  updated_at: string;
};

export async function login(payload: LoginPayload): Promise<LoginResponse> {
  return apiPost<LoginResponse>(endpoints.login, payload);
}

export async function getMe(): Promise<CurrentUser> {
  return apiGet<CurrentUser>(endpoints.me);
}