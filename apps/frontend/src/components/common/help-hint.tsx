interface HelpHintProps {
  title: string;
  description: string;
}

export function HelpHint({ title, description }: HelpHintProps) {
  return (
    <div className="help-hint">
      <h4 className="help-hint__title">{title}</h4>
      <p className="help-hint__description">{description}</p>
    </div>
  );
}