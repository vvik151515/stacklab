export type Attrs = Record<string, unknown> & { params?: Record<string, string> };

export interface AstNode {
  type: string;
  attrs?: Attrs;
  children?: AstNode[];
  text?: string;
  line?: number;
}

export interface GlossaryEntry {
  hu?: string;
  en?: string;
  definition?: string;
  example?: string;
}

export interface Evidence {
  type: string;
  source?: string;
  url?: string;
  excerpt?: string;
  checked?: string;
  version?: string;
  example?: string;
  path?: string;
  note?: string;
  by?: string;
}

export interface Claim {
  id: string;
  text?: string;
  evidence?: Evidence[];
}

export interface CodeRef {
  repo?: string;
  path?: string;
  start?: number;
  end?: number;
  text?: string;
  stale?: boolean;
  error?: string;
}

export interface ItemProgress {
  attempts: number;
  solved?: boolean;
  hints?: number;
  revealed?: boolean;
  last?: Record<string, unknown>;
}

export interface Progress {
  items: Record<string, ItemProgress>;
  flags: string[];
  code: Record<string, string>;
  position: string | null;
}

export interface QaDimension {
  state: string;
  reasons?: string[];
  exempt?: string;
}

export interface Chapter {
  id: string;
  pack: string;
  meta: Record<string, unknown> & { title?: string; title_en?: string; objectives?: { id: string; text: string }[] };
  body: AstNode;
  glossary: Record<string, GlossaryEntry>;
  claims: Record<string, Claim>;
  code_refs: Record<string, CodeRef>;
  checks: string[];
  qa: { checked?: string; current?: boolean; dimensions: Record<string, QaDimension> } | null;
  registry: { hu: string; en: string; prerequisites: string[] };
  progress: Progress;
}

export interface LibraryChapter {
  id: string;
  hu: string;
  en: string;
  target: string;
  prerequisites: string[];
  available: boolean;
  states: Record<string, string>;
}

export interface Library {
  packs: { id: string; hu: string; en: string; private: boolean; chapters: LibraryChapter[] }[];
  dimensions: { id: string; hu: string; en: string; required_from: string }[];
  summary: {
    chapters: Record<string, { items: number; last: string }>;
    last_position: { chapter: string; anchor: string; ts: string } | null;
  };
}

export interface Explanation {
  type: string;
  title: string;
  meaning: string;
  causes: string[];
  check: string;
  line_text?: string;
}

export interface RunResult {
  exit_code: number | null;
  timed_out: boolean;
  stdout: string;
  stderr: string;
  seconds: number;
  explanation: Explanation | null;
}

export interface TraceStep {
  line: number;
  event: "line" | "return" | "exception";
  function: string;
  stack: string[];
  locals: Record<string, { type: string; repr: string }>;
  globals?: Record<string, { type: string; repr: string }>;
  stdout_len: number;
  value?: { type: string; repr: string };
  exception?: string;
}

export interface TraceResult {
  steps: TraceStep[];
  stdout: string;
  truncated: boolean;
  error: { type: string; message: string; line: number | null } | null;
  explanation?: Explanation | null;
}

export interface CheckResult {
  loaded: boolean;
  load_error: { type: string; message: string; line: number | null } | null;
  stdout: string;
  checks: { name: string; title: string; passed: boolean; message: string }[];
  passed: boolean;
  explanation?: Explanation | null;
}
