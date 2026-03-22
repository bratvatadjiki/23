type Props = {
  title: string;
  message?: string;
};

export function SubmitScreen({ title, message }: Props) {
  return (
    <div style={{ maxWidth: 700, margin: "40px auto", padding: 24 }}>
      <h1>{title}</h1>
      <p>{message || "Ваши ответы успешно отправлены."}</p>
    </div>
  );
}