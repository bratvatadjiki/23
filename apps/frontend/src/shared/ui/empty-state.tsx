type EmptyStateProps = {
  title: string;
  description?: string;
};

export function EmptyState({ title, description }: EmptyStateProps) {
  return (
    <div
      style={{
        padding: 24,
        border: "1px dashed #d1d5db",
        borderRadius: 16,
        textAlign: "center",
        color: "#6b7280",
      }}
    >
      <h3 style={{ marginBottom: 8 }}>{title}</h3>
      {description ? <p>{description}</p> : null}
    </div>
  );
}