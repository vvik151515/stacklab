import { type ReactNode, useState } from "react";
import { vi } from "vitest";
import { buildIndex, ChapterContext, type ChapterCtx } from "../src/chapter";
import type { AstNode, Chapter, ItemProgress } from "../src/types";
import recorded from "./data/chapter.json";

export interface Asked { method: string; path: string; body: unknown; headers: Record<string, string> }
type Answer = unknown | ((asked: Asked) => unknown);

/** Refuses a request the way the server does. */
export class Refused {
  constructor(readonly status: number, readonly detail: string) {}
}

/** Stands in for the server. The keys look like "GET profiles"; a request nobody expected fails the test. */
export function server(answers: Record<string, Answer>): Asked[] {
  const asked: Asked[] = [];
  vi.stubGlobal("fetch", async (url: string, init: RequestInit = {}) => {
    const one: Asked = {
      method: init.method ?? "GET",
      path: url.replace(/^\/api\//, ""),
      body: typeof init.body === "string" ? JSON.parse(init.body) : undefined,
      headers: init.headers as Record<string, string>,
    };
    asked.push(one);
    const key = `${one.method} ${one.path}`;
    if (!(key in answers)) throw new Error(`unexpected request: ${key}`);
    const answer = answers[key];
    const given = typeof answer === "function" ? await (answer as (a: Asked) => unknown)(one) : answer;
    if (given instanceof Refused) return new Response(JSON.stringify({ detail: given.detail }), { status: given.status });
    return new Response(JSON.stringify(given));
  });
  return asked;
}

export const chapter = {
  id: "X1",
  pack: "X",
  names: { ex1: "1. példa", q1: "1. kérdés" },
  meta: recorded.meta,
  body: recorded.body as AstNode,
  glossary: {},
  claims: {},
  code_refs: {},
  checks: [],
  trials: {},
  recalls: {},
  puzzles: [],
  qa: null,
  registry: { hu: "Próbafejezet", en: "Trial chapter", prerequisites: [] },
  path: { number: 1, available: ["X1"], stage: null, introduces: [], prerequisites: [], thread: null },
  progress: { items: {}, flags: [], code: {}, position: null },
  shelf: null,
} as Chapter;

/** The first node of the chapter that fits. */
export function node(fits: (n: AstNode) => boolean, from: AstNode = chapter.body): AstNode {
  const found = (n: AstNode): AstNode | undefined => (fits(n) ? n : (n.children ?? []).map(found).find(Boolean));
  return found(from)!;
}

export interface Recorded { item: string; kind: string; payload?: Record<string, unknown> }

/** Puts a component into an open chapter, and writes down the events it records. */
export function InChapter({ children, events = [], progress = {} }: { children: ReactNode; events?: Recorded[]; progress?: Partial<Chapter["progress"]> }) {
  const [items, setItems] = useState<Record<string, ItemProgress>>({});
  const open = { ...chapter, progress: { ...chapter.progress, ...progress } };
  const ctx: ChapterCtx = {
    chapter: open,
    index: buildIndex(open.body),
    record: (item, kind, payload) => events.push({ item, kind, payload }),
    item: (id) => items[id],
    updateItem: (id, patch) => setItems((all) => ({ ...all, [id]: { ...{ attempts: 0 }, ...all[id], ...patch } })),
    flags: new Set(),
    toggleFlag: () => {},
  };
  return <ChapterContext.Provider value={ctx}>{children}</ChapterContext.Provider>;
}
