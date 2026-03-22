import { DevNav } from "@/components/common/dev-nav";
import { SubmissionsScreen } from "@/widgets/submissions-screen";

type Props = {
  params: {
    id: string;
  };
};

export default function SubmissionsPage({ params }: Props) {
  return (
    <>
      <DevNav />
      <SubmissionsScreen testId={params.id} />
    </>
  );
}