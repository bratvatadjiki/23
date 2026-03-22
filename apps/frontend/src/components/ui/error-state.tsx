interface ErrorStateProps {
  title: string;
  description?: string;
}

export function ErrorState({ title, description }: ErrorStateProps) {
  return (
    <div className="ui-error-state">
      <h3 className="ui-error-state__title">{title}</h3>
      {description ? (
        <p className="ui-error-state__description">{description}</p>
      ) : null}
    </div>
  );
}