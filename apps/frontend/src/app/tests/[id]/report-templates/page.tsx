import { ReportTemplatesScreen } from "@/widgets/report-templates-screen";

type Props = {
  params: {
    id: string;
  };
};

export default function ReportTemplatesPage({ params }: Props) {
  return <ReportTemplatesScreen testId={params.id} />;
}