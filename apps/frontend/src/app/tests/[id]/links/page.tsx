import { LinksScreen } from "@/widgets/links-screen";

type Props = {
  params: {
    id: string;
  };
};

export default function LinksPage({ params }: Props) {
  return <LinksScreen testId={params.id} />;
}