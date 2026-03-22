type Props = {
  submissionId: string;
};

export function ReportActions({ submissionId }: Props) {
  const base = `http://localhost:8000/submissions/${submissionId}/reports`;

  return (
    <div style={{ display: "flex", gap: 8, flexWrap: "wrap" }}>
      <a href={`${base}/client/html`} target="_blank" rel="noreferrer">
        <button type="button">HTML клиент</button>
      </a>

      <a href={`${base}/client/docx`} target="_blank" rel="noreferrer">
        <button type="button">DOCX клиент</button>
      </a>

      <a href={`${base}/psychologist/html`} target="_blank" rel="noreferrer">
        <button type="button">HTML проф.</button>
      </a>

      <a href={`${base}/psychologist/docx`} target="_blank" rel="noreferrer">
        <button type="button">DOCX проф.</button>
      </a>
    </div>
  );
}