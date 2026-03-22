import { Card } from "@/components/ui/card";

interface PublicCardPreviewProps {
  fullName: string;
  description: string;
}

export function PublicCardPreview({
  fullName,
  description,
}: PublicCardPreviewProps) {
  return (
    <Card>
      <div className="public-card-preview">
        <div className="public-card-preview__avatar">П</div>
        <h3 className="public-card-preview__name">{fullName}</h3>
        <p className="public-card-preview__description">{description}</p>
      </div>
    </Card>
  );
}