type Props = {
  value: number;
};

export function ProgressBar({ value }: Props) {
  return (
    <div style={{ marginBottom: 20 }}>
      <div style={{ marginBottom: 8 }}>Прогресс: {value}%</div>
      <div
        style={{
          width: "100%",
          height: 10,
          background: "#e5e7eb",
          borderRadius: 999,
          overflow: "hidden",
        }}
      >
        <div
          style={{
            width: `${value}%`,
            height: "100%",
            background: "#2563eb",
          }}
        />
      </div>
    </div>
  );
}