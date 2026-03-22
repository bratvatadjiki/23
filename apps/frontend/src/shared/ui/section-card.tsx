import { PropsWithChildren } from "react";

export function SectionCard({ children }: PropsWithChildren) {
  return (
    <div
      style={{
        background: "#fff",
        borderRadius: 18,
        border: "1px solid #e5e7eb",
        padding: 20,
      }}
    >
      {children}
    </div>
  );
}