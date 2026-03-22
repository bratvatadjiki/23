"use client";

import { ReactNode } from "react";
import { AppHeader } from "./app-header";
import { AppSidebar } from "./app-sidebar";

interface AppShellProps {
  children: ReactNode;
}

export function AppShell({ children }: AppShellProps) {
  return (
    <div className="app-shell">
      <AppSidebar />

      <div className="app-shell__main">
        <AppHeader />
        <main className="app-shell__content">{children}</main>
      </div>
    </div>
  );
}