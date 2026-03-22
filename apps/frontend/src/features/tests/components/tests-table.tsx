import Link from "next/link";
import { Badge } from "@/components/ui/badge";
import { EmptyState } from "@/components/ui/empty-state";
import { Table } from "@/components/ui/table";

interface TestItem {
  id: string;
  title: string;
  status: "draft" | "published" | "archived";
  submissionsCount: number;
  lastSubmissionAt: string | null;
}

interface TestsTableProps {
  items: TestItem[];
}

function getTestStatusVariant(status: TestItem["status"]) {
  switch (status) {
    case "published":
      return "success";
    case "draft":
      return "warning";
    case "archived":
      return "default";
    default:
      return "default";
  }
}

function getTestStatusLabel(status: TestItem["status"]) {
  switch (status) {
    case "published":
      return "Опубликован";
    case "draft":
      return "Черновик";
    case "archived":
      return "Архив";
    default:
      return status;
  }
}

export function TestsTable({ items }: TestsTableProps) {
  if (!items.length) {
    return (
      <EmptyState
        title="Тестов пока нет"
        description="Создай первый тест, чтобы начать собирать прохождения."
      />
    );
  }

  return (
    <Table
      headers={[
        "Название",
        "Статус",
        "Количество прохождений",
        "Последнее прохождение",
        "Действия",
      ]}
    >
      {items.map((test) => (
        <tr key={test.id}>
          <td>
            <Link href={`/tests/${test.id}`} className="table-primary-link">
              {test.title}
            </Link>
          </td>
          <td>
            <Badge variant={getTestStatusVariant(test.status)}>
              {getTestStatusLabel(test.status)}
            </Badge>
          </td>
          <td>{test.submissionsCount}</td>
          <td>{test.lastSubmissionAt ?? "—"}</td>
          <td>
            <div className="table-actions">
              <Link href={`/tests/${test.id}`} className="table-link-button">
                Открыть
              </Link>
              <button className="table-link-button">
                Скопировать ссылку
              </button>
            </div>
          </td>
        </tr>
      ))}
    </Table>
  );
}