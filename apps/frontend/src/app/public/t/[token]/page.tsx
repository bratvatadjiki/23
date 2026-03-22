import { PublicTestScreen } from "@/widgets/public-test-screen";

type Props = {
  params: {
    token: string;
  };
};

export default function PublicTestPage({ params }: Props) {
  return <PublicTestScreen token={params.token} />;
}