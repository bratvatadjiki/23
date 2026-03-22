"use client";

import { useCurrentUser } from "@/shared/hooks/use-current-user";

export function AppHeader() {
  const { user, isLoading } = useCurrentUser();

  return (
    <header className="app-header">
      <div>
        <h2 className="app-header__title">Психатестика</h2>
        <p className="app-header__subtitle">Панель управления</p>
      </div>

      <div className="app-header__user">
        {isLoading ? "Загрузка..." : user?.fullName ?? user?.email ?? "Гость"}
      </div>
    </header>
  );
}