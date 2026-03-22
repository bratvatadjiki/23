import { ButtonHTMLAttributes, ReactNode } from "react";

interface IconButtonProps extends ButtonHTMLAttributes<HTMLButtonElement> {
  children: ReactNode;
}

export function IconButton({ children, ...props }: IconButtonProps) {
  return (
    <button className="ui-icon-button" {...props}>
      {children}
    </button>
  );
}