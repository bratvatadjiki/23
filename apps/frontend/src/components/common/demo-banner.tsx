import { Badge } from "@/components/ui/badge";

export function DemoBanner() {
  return (
    <div className="demo-banner">
      <div className="demo-banner__content">
        <div>
          <h3 className="demo-banner__title"></h3>
          <p className="demo-banner__text">
            Сейчас страницы работают на mock-данных и готовы для поэтапного
            подключения реального backend API.
          </p>
        </div>

        <Badge variant="warning"></Badge>
      </div>
    </div>
  );
}