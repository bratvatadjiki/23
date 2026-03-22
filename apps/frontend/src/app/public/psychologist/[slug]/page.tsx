import { PsychologistCardScreen } from "@/widgets/psychologist-card-screen";

type Props = {
  params: {
    slug: string;
  };
};

export default function PsychologistCardPage({ params }: Props) {
  return <PsychologistCardScreen slug={params.slug} />;
}