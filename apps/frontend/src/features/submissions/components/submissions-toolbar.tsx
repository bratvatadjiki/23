"use client";

import { Input } from "@/components/ui/input";

interface SubmissionsToolbarProps {
  query: string;
  onQueryChange: (value: string) => void;
  sourceFilter: string;
  onSourceFilterChange: (value: string) => void;
  sources: string[];
  resultsCount: number;
}

export function SubmissionsToolbar({
  query,
  onQueryChange,
  sourceFilter,
  onSourceFilterChange,
  sources,
  resultsCount,
}: SubmissionsToolbarProps) {
  return (
    <div className="submissions-toolbar">
      <div className="submissions-toolbar__filters">
        <div className="submissions-toolbar__search">
          <label className="submissions-toolbar__label">Поиск</label>
          <Input
            placeholder="ФИО, email или телефон"
            value={query}
            onChange={(e) => onQueryChange(e.target.value)}
          />
        </div>

        <div className="submissions-toolbar__select-wrap">
          <label className="submissions-toolbar__label">Источник ссылки</label>
          <select
            className="submissions-toolbar__select"
            value={sourceFilter}
            onChange={(e) => onSourceFilterChange(e.target.value)}
          >
            <option value="all">Все источники</option>
            {sources.map((source) => (
              <option key={source} value={source}>
                {source}
              </option>
            ))}
          </select>
        </div>
      </div>

      <div className="submissions-toolbar__meta">
        Найдено результатов: <strong>{resultsCount}</strong>
      </div>
    </div>
  );
}