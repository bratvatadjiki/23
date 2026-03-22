"use client";

const links = [
  { href: "/tests/test-1/builder", label: "Builder" },
  { href: "/tests/test-1/links", label: "Links" },
  { href: "/tests/test-1/submissions", label: "Submissions" },
  { href: "/tests/test-1/report-templates", label: "Report Templates" },
  { href: "/public/t/demo-token", label: "Public Test" },
  { href: "/public/psychologist/demo-psychologist", label: "Psychologist Card" },
];

export function DevNav() {
  return (
    <div
      style={{
        position: "sticky",
        top: 0,
        zIndex: 20,
        background: "#ffffff",
        borderBottom: "1px solid #e5e7eb",
        padding: "12px 16px",
      }}
    >
      <div
        style={{
          maxWidth: 1200,
          margin: "0 auto",
          display: "flex",
          gap: 12,
          flexWrap: "wrap",
        }}
      >
        {links.map((link) => (
          <a
            key={link.href}
            href={link.href}
            style={{
              textDecoration: "none",
              padding: "8px 12px",
              borderRadius: 10,
              border: "1px solid #d1d5db",
              color: "#111827",
              background: "#f9fafb",
            }}
          >
            {link.label}
          </a>
        ))}
      </div>
    </div>
  );
}