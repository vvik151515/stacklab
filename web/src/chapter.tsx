import { article, textOf } from "./labels";
import { createContext, useContext } from "react";
import type { AstNode, Chapter, GivenFile, ItemProgress } from "./types";

export interface ChapterIndex {
  examples: Record<string, AstNode>;
  outputs: Record<string, string>;
  inputs: Record<string, string>;
  /** The files next to an example or a task. */
  files: Record<string, GivenFile[]>;
  explains: Record<string, AstNode>;
  hints: Record<string, AstNode[]>;
  solutions: Record<string, AstNode>;
  starters: Record<string, string>;
  references: Record<string, string>;
  /** Other right solutions, shown next to the reference (``solves=<id> alt=<name>``). */
  others: Record<string, { name: string; code: string }[]>;
}

export interface ChapterCtx {
  chapter: Chapter;
  index: ChapterIndex;
  record: (item: string, kind: string, payload?: Record<string, unknown>) => void;
  item: (id: string) => ItemProgress | undefined;
  updateItem: (id: string, patch: Partial<ItemProgress>) => void;
  flags: Set<string>;
  toggleFlag: (section: string) => void;
}

export const ChapterContext = createContext<ChapterCtx | null>(null);

export function useChapter(): ChapterCtx {
  const ctx = useContext(ChapterContext);
  if (!ctx) throw new Error("useChapter outside a chapter");
  return ctx;
}

/** A task with a changed requirement continues the learner's own solution of an earlier one (``follows=``, ADR 0031). */
export function earlierWork({ chapter, index, item }: ChapterCtx, follows: string | undefined) {
  if (!follows) return { reached: true, own: false, code: undefined };
  const earlier = item(follows);
  const own = Boolean(earlier?.solved);
  const reached = own || Boolean(earlier?.revealed);
  return { reached, own, code: reached ? (own && chapter.progress.code[follows]) || index.references[follows] : undefined };
}

export const params = (n: AstNode): Record<string, string> => (n.attrs?.params as Record<string, string>) ?? {};

export { article, textOf };

export function slug(s: string): string {
  return s
    .normalize("NFD")
    .replace(/[\u0300-\u036f]/g, "")
    .toLowerCase()
    .replace(/[^a-z0-9]+/g, "-")
    .replace(/^-|-$/g, "")
    .slice(0, 60);
}

function add<T>(lists: Record<string, T[]>, key: string, item: T) {
  if (lists[key]) lists[key].push(item);
  else lists[key] = [item];
}

export function buildIndex(body: AstNode): ChapterIndex {
  const ix: ChapterIndex = { examples: {}, outputs: {}, inputs: {}, files: {}, explains: {}, hints: {}, solutions: {}, starters: {}, references: {}, others: {} };
  const walk = (n: AstNode) => {
    const p = params(n);
    if (n.type === "code") {
      const lang = n.attrs?.lang;
      if (lang === "python" && p.starter) ix.starters[p.starter] = n.text ?? "";
      else if (lang === "python" && p.solves && p.alt) add(ix.others, p.solves, { name: p.alt, code: n.text ?? "" });
      else if (lang === "python" && p.solves) ix.references[p.solves] = n.text ?? "";
      else if (lang === "python" && p.id) ix.examples[p.id] = n;
      else if (lang === "output" && p.for) ix.outputs[p.for] = n.text ?? "";
      else if (lang === "stdin" && p.for) ix.inputs[p.for] = n.text ?? "";
      else if (lang === "file" && p.for) {
        const text = (n.text ?? "").replace(/\n+$/, "");
        const file = { name: p.name, text: text ? `${text}\n` : "", ...(p.encoding && { encoding: p.encoding }), ...(p.newline && { newline: p.newline }) };
        for (const target of p.for.split(/\s+/)) add(ix.files, target, file);
      }
    }
    if (n.type === "directive") {
      const name = n.attrs?.name;
      if (name === "explain" && p.for) ix.explains[p.for] = n;
      if (name === "hint" && p.for) add(ix.hints, p.for, n);
      if (name === "solution" && p.for) ix.solutions[p.for] = n;
    }
    (n.children ?? []).forEach(walk);
  };
  walk(body);
  for (const list of Object.values(ix.hints)) list.sort((a, b) => Number(params(a).level ?? 1) - Number(params(b).level ?? 1));
  return ix;
}

/** Nodes shown inside their target (an example, exercise or check), not in the text flow. */
export function isAttached(n: AstNode): boolean {
  if (n.type === "directive") return ["explain", "hint", "solution"].includes(String(n.attrs?.name));
  if (n.type === "code") {
    const p = params(n);
    return n.attrs?.lang === "output" || Boolean(p.starter) || Boolean(p.solves);
  }
  return false;
}
