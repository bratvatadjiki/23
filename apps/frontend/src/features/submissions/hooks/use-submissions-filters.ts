"use client";

import { useMemo, useState } from "react";

export interface SubmissionListItem {
  id: string;
  fullName: string;
  submittedAt: string;
  source: string;
  phone?: string;
  email?: string;
}

export function useSubmissionsFilters(items: SubmissionListItem[]) {
  const [query, setQuery] = useState("");
  const [sourceFilter, setSourceFilter] = useState("all");

  const sources = useMemo(() => {
    const unique = Array.from(new Set(items.map((item) => item.source)));
    return unique;
  }, [items]);

  const filteredItems = useMemo(() => {
    return items.filter((item) => {
      const matchesQuery =
        !query.trim() ||
        item.fullName.toLowerCase().includes(query.toLowerCase()) ||
        (item.email ?? "").toLowerCase().includes(query.toLowerCase()) ||
        (item.phone ?? "").toLowerCase().includes(query.toLowerCase());

      const matchesSource =
        sourceFilter === "all" || item.source === sourceFilter;

      return matchesQuery && matchesSource;
    });
  }, [items, query, sourceFilter]);

  return {
    query,
    setQuery,
    sourceFilter,
    setSourceFilter,
    sources,
    filteredItems,
  };
}