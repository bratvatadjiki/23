"use client";

import { useEffect, useState } from "react";
import { getMe } from "@/shared/api/auth";
import { User } from "@/types/user";
import { env } from "@/shared/config/env";

const mockUser: User = {
  id: "mock-user-1",
  email: "psychologist@test.local",
  role: "psychologist",
  fullName: "Тест психолог",
  isBlocked: false,
  accessUntil: "2026-12-31",
};

export function useCurrentUser() {
  const [user, setUser] = useState<User | null>(null);
  const [isLoading, setIsLoading] = useState(true);
  const [isAuthenticated, setIsAuthenticated] = useState(false);

  useEffect(() => {
    let isMounted = true;

    async function loadUser() {
      if (env.mockAuthEnabled) {
        if (!isMounted) return;

        setUser(mockUser);
        setIsAuthenticated(true);
        setIsLoading(false);
        return;
      }

      try {
        const me = await getMe();

        if (!isMounted) return;

        setUser(me);
        setIsAuthenticated(true);
      } catch {
        if (!isMounted) return;

        setUser(null);
        setIsAuthenticated(false);
      } finally {
        if (!isMounted) return;
        setIsLoading(false);
      }
    }

    loadUser();

    return () => {
      isMounted = false;
    };
  }, []);

  return {
    user,
    isLoading,
    isAuthenticated,
  };
}