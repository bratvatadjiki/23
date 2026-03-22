import { ClientField, ClientIdentity } from "../model";

type Props = {
  fields: ClientField[];
  value: ClientIdentity;
  onChange: (value: ClientIdentity) => void;
};

export function ClientForm({ fields, value, onChange }: Props) {
  return (
    <div style={{ display: "grid", gap: 16 }}>
      {fields.map((field) => (
        <label key={field.code} style={{ display: "grid", gap: 6 }}>
          <span>
            {field.label}
            {field.required ? " *" : ""}
          </span>
          <input
            type={field.type}
            value={value[field.code] || ""}
            onChange={(e) =>
              onChange({
                ...value,
                [field.code]: e.target.value,
              })
            }
            style={{
              padding: "12px 14px",
              borderRadius: 10,
              border: "1px solid #d1d5db",
            }}
          />
        </label>
      ))}
    </div>
  );
}