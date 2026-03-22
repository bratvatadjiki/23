"use client";

import { Button } from "@/components/ui/button";

interface RefreshSubmissionsButtonProps {
  onRefresh?: () => void;
}

export function RefreshSubmissionsButton({
  onRefresh,
}: RefreshSubmissionsButtonProps) {
  return <Button onClick={onRefresh}>Обновить результаты</Button>;
}