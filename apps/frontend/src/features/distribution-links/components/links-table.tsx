"use client";

import { useState } from "react";
import { DistributionLink } from "../model";
import { CopyLinkButton } from "./copy-link-button";
import { LinkStatusBadge } from "./link-status-badge";

type Props = {
  links: DistributionLink[];
  onRename: (linkId: string, nextTitle: string) => Promise<void>;
  onToggle: (linkId: string, nextIsActive: boolean) => Promise<void>;
  onDelete: (linkId: string) => Promise<void>;
};

export function LinksTable({
  links,
  onRename,
  onToggle,
  onDelete,
}: Props) {
  const [editingId, setEditingId] = useState<string | null>(null);
  const [draftTitle, setDraftTitle] = useState("");

  async function handleSave(linkId: string) {
    if (!draftTitle.trim()) {
      alert("Название не может быть пустым");
      return;
    }

    await onRename(linkId, draftTitle.trim());
    setEditingId(null);
    setDraftTitle("");
  }

  return (
    <table style={{ width: "100%", borderCollapse: "collapse" }}>
      <thead>
        <tr>
          <th align="left">Название</th>
          <th align="left">Статус</th>
          <th align="left">Использований</th>
          <th align="left">Ссылка</th>
          <th align="left">Действия</th>
        </tr>
      </thead>

      <tbody>
        {links.map((link) => {
          const fullUrl = `http://localhost:3000/public/t/${link.token}`;
          const isEditing = editingId === link.id;

          return (
            <tr key={link.id} style={{ borderTop: "1px solid #e5e7eb" }}>
              <td style={{ padding: "12px 8px", minWidth: 220 }}>
                {isEditing ? (
                  <div style={{ display: "flex", gap: 8 }}>
                    <input
                      value={draftTitle}
                      onChange={(e) => setDraftTitle(e.target.value)}
                      style={{
                        padding: "8px 10px",
                        borderRadius: 8,
                        border: "1px solid #d1d5db",
                      }}
                    />
                    <button type="button" onClick={() => handleSave(link.id)}>
                      Сохранить
                    </button>
                  </div>
                ) : (
                  <div style={{ fontWeight: 600 }}>{link.title}</div>
                )}
              </td>

              <td style={{ padding: "12px 8px" }}>
                <LinkStatusBadge isActive={link.isActive} />
              </td>

              <td style={{ padding: "12px 8px" }}>
                {link.currentUses}
                {link.maxUses ? ` / ${link.maxUses}` : ""}
              </td>

              <td style={{ padding: "12px 8px", color: "#6b7280", maxWidth: 240 }}>
                <div
                  style={{
                    overflow: "hidden",
                    textOverflow: "ellipsis",
                    whiteSpace: "nowrap",
                  }}
                  title={fullUrl}
                >
                  {fullUrl}
                </div>
              </td>

              <td style={{ padding: "12px 8px" }}>
                <div style={{ display: "flex", gap: 8, flexWrap: "wrap" }}>
                  <CopyLinkButton value={fullUrl} />

                  {!isEditing ? (
                    <button
                      type="button"
                      onClick={() => {
                        setEditingId(link.id);
                        setDraftTitle(link.title);
                      }}
                    >
                      Переименовать
                    </button>
                  ) : (
                    <button
                      type="button"
                      onClick={() => {
                        setEditingId(null);
                        setDraftTitle("");
                      }}
                    >
                      Отмена
                    </button>
                  )}

                  <button
                    type="button"
                    onClick={() => onToggle(link.id, !link.isActive)}
                  >
                    {link.isActive ? "Отключить" : "Включить"}
                  </button>

                  <button
                    type="button"
                    onClick={() => onDelete(link.id)}
                    style={{
                      color: "#b91c1c",
                    }}
                  >
                    Удалить
                  </button>
                </div>
              </td>
            </tr>
          );
        })}
      </tbody>
    </table>
  );
}