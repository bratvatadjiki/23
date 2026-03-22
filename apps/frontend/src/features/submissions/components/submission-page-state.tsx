import { Loader } from "@/components/ui/loader";
import { ErrorState } from "@/components/ui/error-state";
import { EmptyState } from "@/components/ui/empty-state";

interface SubmissionPageStateProps {
  mode: "loading" | "error" | "empty";
}

export function SubmissionPageState({
  mode,
}: SubmissionPageStateProps) {
  if (mode === "loading") {
    return <Loader />;
  }

  if (mode === "error") {
    return (
      <ErrorState
        title="Не удалось загрузить данные"
        description="Попробуй обновить страницу или повторить запрос позже."
      />
    );
  }

  return (
    <EmptyState
      title="Данные не найдены"
      description="Возможно, результат был удалён или ещё не загружен."
    />
  );
}