type Props = {
  photoUrl?: string;
  fullName: string;
};

export function PsychologistAvatar({ photoUrl, fullName }: Props) {
  if (photoUrl) {
    return (
      <img
        src={photoUrl}
        alt={fullName}
        style={{
          width: 140,
          height: 140,
          borderRadius: "50%",
          objectFit: "cover",
          border: "4px solid #fff",
          boxShadow: "0 8px 24px rgba(0,0,0,0.08)",
        }}
      />
    );
  }

  return (
    <div
      style={{
        width: 140,
        height: 140,
        borderRadius: "50%",
        background: "#e5e7eb",
        display: "flex",
        alignItems: "center",
        justifyContent: "center",
        fontSize: 42,
        fontWeight: 700,
        color: "#374151",
        border: "4px solid #fff",
        boxShadow: "0 8px 24px rgba(0,0,0,0.08)",
      }}
    >
      {fullName.charAt(0).toUpperCase()}
    </div>
  );
}