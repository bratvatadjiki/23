import { ReactNode } from "react";
import { AppShell } from "@/components/common/app-shell";
import { ProtectedGuard } from "@/components/common/protected-guard";

export default function ProtectedLayout({
  children,
}: {
  children: ReactNode;
}) {
  return (
    <ProtectedGuard>
      <AppShell>{children}</AppShell>
    </ProtectedGuard>
  );
}