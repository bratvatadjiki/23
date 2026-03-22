"use client";

import { copyToClipboard } from "@/shared/utils/clipboard";

type Props = {
  value: string;
};

export function CopyLinkButton({ value }: Props) {
  async function handleCopy() {
    await copyToClipboard(value);
    alert("Ссылка скопирована");
  }

  return (
    <button type="button" onClick={handleCopy}>
      Скопировать
    </button>
  );
}