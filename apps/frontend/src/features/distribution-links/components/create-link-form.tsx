"use client";

import { useState } from "react";

type Props = {
  onCreate: (payload: { title: string; maxUses?: number | null }) => Promise<void>;
};

export function CreateLinkForm({ onCreate }: Props) {
  const [title, setTitle] = useState("");
  const [maxUses, setMaxUses] = useState("");

  async function handleSubmit() {
    if (!title.trim()) {
      alert("Введите название ссылки");
      return;
    }

    await onCreate({
      title: title.trim(),
      maxUses: maxUses ? Number(maxUses) : null,
    });

    setTitle("");
    setMaxUses("");
  }

  return (
    <div style={{ display: "grid", gap: 12 }}>
      <input
        placeholder="Название ссылки, например: Школа-234"
        value={title}
        onChange={(e) => setTitle(e.target.value)}
        style={{
          padding: "12px 14px",
          borderRadius: 10,
          border: "1px solid #d1d5db",
        }}
      />

      <input
        placeholder="Лимит использований (необязательно)"
        type="number"
        value={maxUses}
        onChange={(e) => setMaxUses(e.target.value)}
        style={{
          padding: "12px 14px",
          borderRadius: 10,
          border: "1px solid #d1d5db",
        }}
      />

      <button type="button" onClick={handleSubmit}>
        Создать ссылку
      </button>
    </div>
  );
}