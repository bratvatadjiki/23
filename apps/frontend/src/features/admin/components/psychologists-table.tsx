import { Badge } from "@/components/ui/badge";
import { EmptyState } from "@/components/ui/empty-state";
import { Table } from "@/components/ui/table";

interface PsychologistItem {
  id: string;
  fullName: string;
  email: string;
  accessUntil: string;
  status: "active" | "blocked" | "expired";
}

interface PsychologistsTableProps {
  items: PsychologistItem[];
}

function getStatusVariant(status: PsychologistItem["status"]) {
  switch (status) {
    case "active":
      return "success";
    case "blocked":
      return "danger";
    case "expired":
      return "warning";
    default:
      return "default";
  }
}

function getStatusLabel(status: PsychologistItem["status"]) {
  switch (status) {
    case "active":
      return "Активен";
    case "blocked":
      return "Заблокирован";
    case "expired":
      return "Истёк";
    default:
      return status;
  }
}

export function PsychologistsTable({ items }: PsychologistsTableProps) {
  if (!items.length) {
    return (
      <EmptyState
        title="Психологов пока нет"
        description="Создай первого психолога, чтобы начать работу с системой."
      />
    );
  }

  return (
    <Table headers={["ФИО", "Email", "Доступ до", "Статус", "Действия"]}>
      {items.map((psychologist) => (
        <tr key={psychologist.id}>
          <td>{psychologist.fullName}</td>
          <td>{psychologist.email}</td>
          <td>{psychologist.accessUntil}</td>
          <td>
            <Badge variant={getStatusVariant(psychologist.status)}>
              {getStatusLabel(psychologist.status)}
            </Badge>
          </td>
          <td>
            <div className="table-actions">
              <button className="table-link-button">Открыть</button>
              <button className="table-link-button">Продлить</button>
            </div>
          </td>
        </tr>
      ))}
    </Table>
  );
}