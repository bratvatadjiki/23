type Props = {
  about: string;
};

export function PsychologistBio({ about }: Props) {
  return (
    <div
      style={{
        padding: 20,
        borderRadius: 16,
        border: "1px solid #e5e7eb",
        background: "#fff",
      }}
    >
      <h3 style={{ marginBottom: 12 }}>О специалисте</h3>
      <p
        style={{
          margin: 0,
          lineHeight: 1.7,
          color: "#374151",
          whiteSpace: "pre-wrap",
        }}
      >
        {about}
      </p>
    </div>
  );
}