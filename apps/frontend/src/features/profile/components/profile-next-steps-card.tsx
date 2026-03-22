import { Card } from "@/components/ui/card";

export function ProfileNextStepsCard() {
  return (
    <Card>
      <div className="profile-next-steps">
        <h3 className="profile-next-steps__title">Следующие шаги</h3>

        <ul className="profile-next-steps__list">
          <li>Подключить сохранение профиля через backend</li>
          <li>Добавить загрузку фото психолога</li>
          <li>Подключить markdown-редактор для блока “О себе”</li>
          <li>Сделать живой preview публичной карточки</li>
        </ul>
      </div>
    </Card>
  );
}