import { BuilderScreen } from "@/widgets/builder-screen";

type Props = {
  params: {
    id: string;
  };
};

export default function BuilderPage({ params }: Props) {
  return <BuilderScreen testId={params.id} />;
}