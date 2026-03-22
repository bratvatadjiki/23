type Props = {
  isActive: boolean;
};

export function LinkStatusBadge({ isActive }: Props) {
  return (
    <span
      style={{
        display: "inline-block",
        padding: "4px 10px",
        borderRadius: 999,
        background: isActive ? "#dcfce7" : "#fee2e2",
        color: isActive ? "#166534" : "#991b1b",
        fontSize: 12,
        fontWeight: 600,
      }}
    >
      {isActive ? "Активна" : "Отключена"}
    </span>
  );
}