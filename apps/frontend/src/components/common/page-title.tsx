import { ReactNode } from "react";

interface PageTitleProps {
  title: string;
  subtitle?: string;
  actions?: ReactNode;
}

export function PageTitle({ title, subtitle, actions }: PageTitleProps) {
  return (
    <div className="page-title">
      <div>
        <h1 className="page-title__heading">{title}</h1>
        {subtitle ? <p className="page-title__subtitle">{subtitle}</p> : null}
      </div>

      {actions ? <div>{actions}</div> : null}
    </div>
  );
}