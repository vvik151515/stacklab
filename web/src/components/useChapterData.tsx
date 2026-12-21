import { useCallback, useEffect, useMemo, useState } from "react";
import { api } from "../api";
import { buildIndex, type ChapterCtx } from "../chapter";
import type { AstNode, Chapter, ItemProgress } from "../types";

export function collect(n: AstNode, pred: (n: AstNode) => boolean, out: AstNode[] = []): AstNode[] {
  if (pred(n)) out.push(n);
  (n.children ?? []).forEach((c) => collect(c, pred, out));
  return out;
}

/** Loads a chapter and provides the shared context (progress, events, flags). */
export function useChapterData(id: string): { ctx: ChapterCtx | null; error: string } {
  const [chapter, setChapter] = useState<Chapter | null>(null);
  const [error, setError] = useState("");
  const [items, setItems] = useState<Record<string, ItemProgress>>({});
  const [flags, setFlags] = useState<Set<string>>(new Set());

  useEffect(() => {
    setChapter(null);
    setError("");
    api
      .chapter(id)
      .then((c) => {
        setChapter(c);
        setItems(c.progress.items);
        setFlags(new Set(c.progress.flags));
      })
      .catch((e) => setError(String(e.message ?? e)));
  }, [id]);

  const record = useCallback((item: string, kind: string, payload: Record<string, unknown> = {}) => {
    api.event(id, item, kind, payload).catch(() => undefined);
  }, [id]);
  const updateItem = useCallback((item: string, patch: Partial<ItemProgress>) => {
    setItems((m) => ({ ...m, [item]: { ...({ attempts: 0 } as ItemProgress), ...m[item], ...patch } }));
  }, []);
  const toggleFlag = useCallback((section: string) => {
    setFlags((f) => {
      const next = new Set(f);
      const on = !next.has(section);
      if (on) next.add(section);
      else next.delete(section);
      api.event(id, section, on ? "flag" : "unflag").catch(() => undefined);
      return next;
    });
  }, [id]);

  const index = useMemo(() => (chapter ? buildIndex(chapter.body) : null), [chapter]);
  const ctx = useMemo<ChapterCtx | null>(
    () =>
      chapter && index
        ? { chapter, index, record, item: (k) => items[k], updateItem, flags, toggleFlag }
        : null,
    [chapter, index, record, items, updateItem, flags, toggleFlag],
  );
  return { ctx, error };
}

export function ChapterError({ id, error }: { id: string; error: string }) {
  return (
    <div className="error-box">
      <p>A(z) {id} fejezet nem tölthető be: {error}</p>
      <p className="muted small">Ha a fejezet egy privát csomagban van, a helyi konfigurációban (config.local.toml) kell megadni az útvonalát.</p>
    </div>
  );
}
