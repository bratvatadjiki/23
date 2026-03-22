type PageTitleProps = {
  title: string;
  subtitle?: string;
};

export function PageTitle({ title, subtitle }: PageTitleProps) {
  return (
    <div style={{ marginBottom: 24 }}>
      <h1 style={{ fontSize: 30, marginBottom: 6 }}>{title}</h1>
      {subtitle ? (
        <p style={{ color: "#6b7280", margin: 0 }}>{subtitle}</p>
      ) : null}
    </div>
  );
}