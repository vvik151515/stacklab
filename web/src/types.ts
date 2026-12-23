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
  /** Id -> "3. kérdés", "2. példa": what is shown instead of an internal id (ADR 0032). */
  names: Record<string, string>;
  meta: Record<string, unknown> & { title?: string; title_en?: string; objectives?: { id: string; text: string }[] };
  body: AstNode;
  glossary: Record<string, GlossaryEntry>;
  claims: Record<string, Claim>;
  code_refs: Record<string, CodeRef>;
  checks: string[];
  check_inputs?: Record<string, string>;
  /** Tasks for which the learner can write test cases before the code. */
  trials: Record<string, TrialShape>;
  /** Task id -> the objectives of earlier chapters it needs; the learner finds out first (ADR 0038). */
  recalls: Record<string, { chapter: string; number: number | null; hu: string; objective: string }[]>;
  puzzles: string[];
  qa: { checked?: string; current?: boolean; dimensions: Record<string, QaDimension> } | null;
  verification?: Verification;
  registry: { hu: string; en: string; prerequisites: string[] };
  path: PathInfo;
  progress: Progress;
  /** the offline documentation, if it was downloaded: which addresses it covers, and where its pages are */
  shelf: { source: string; pages: string } | null;
}

export interface DocsStatus { installed: boolean; version: string | null; size: number; pages: string; busy: boolean; done: number; total: number; error: string }

export interface ThreadInfo {
  id: string;
  hu: string;
  item: string;
  previous: string | null;
  previous_number: number | null;
  start: string | null;
  /** The learner's own latest version from an earlier chapter, where it is from, and the chapters skipped since. */
  own_start?: string | null;
  own_number?: number;
  skipped?: number[];
  reference: string | null;
  chapters: { id: string; number: number | null }[];
}

export interface PathInfo {
  number: number | null;
  available: string[];
  stage: { id: string; hu: string } | null;
  introduces: { id: string; label: string }[];
  prerequisites: { id: string; number: number | null; hu: string; available: boolean }[];
  thread: ThreadInfo | null;
}

export interface LibraryChapter {
  id: string;
  number: number | null;
  stage: string | null;
  /** The first station of the shorter route that needs this chapter. */
  station: string | null;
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
  stages: {
    id: string;
    hu: string;
    en: string;
    goal: string;
    outcomes: Partial<Record<"plan" | "build" | "check" | "operate", string>>;
    project: string | null;
    chapters: string[];
  }[];
  route: { id: string; hu: string; en: string; goal: string }[];
  threads: { id: string; hu: string; en: string; chapters: string[] }[];
  summary: {
    chapters: Record<string, { items: number; last: string }>;
    last_position: { chapter: string; anchor: string; ts: string } | null;
    projects: { chapter: string; item: string; ts: string }[];
  };
}

export interface ProfileInfo {
  id: string;
  name: string;
  created: string;
  last_used: string | null;
  last_position?: { chapter: string; anchor: string; ts: string } | null;
  last_chapter?: { id: string; number: number | null; hu: string } | null;
}

export interface ProfileList {
  profiles: ProfileInfo[];
  deleted: ProfileInfo[];
  first_chapter: string | null;
}

export interface Knowledge {
  chapters: { id: string; number: number | null; hu: string; objectives: number; sides: number; measured: number; mastered: number; weak: string[] }[];
  sides: number;
  measured: number;
  mastered: number;
  lasting: number;
}

export interface Explanation {
  type: string;
  title: string;
  meaning: string;
  causes: string[];
  check: string;
  line_text?: string;
}

/** A file next to the program (``file name= for=``); encoding and newline say how its text becomes bytes. */
export interface GivenFile { name: string; text: string; encoding?: string; newline?: string }
export interface WrittenFile { name: string; state: "new" | "changed" | "deleted"; size: number; text: string; encoding?: string }

export interface RunResult {
  exit_code: number | null;
  timed_out: boolean;
  stdout: string;
  stderr: string;
  seconds: number;
  written?: WrittenFile[];
  explanation: Explanation | null;
}

export interface TraceValue {
  type: string;
  repr: string;
  /** Other names of the very same list, dict or set. */
  same?: string[];
}

/** One operation inside a line, a part that was left out, or the operation at which the line stopped. */
export interface CalcRow {
  expr?: string;
  value?: string | null; // null: the call only printed
  failed?: boolean;
  skipped?: string;
  why?: "and" | "or" | "if";
}

/** One line that ran, with the variables after it. A line that calls a function of the program has two views. */
export interface TraceView {
  line: number;
  kind?: string;
  phase: "whole" | "into" | "back";
  function: string;
  stack: string[];
  locals: Record<string, TraceValue>;
  /** What a changed name stood for before the line. */
  before: Record<string, string>;
  globals?: Record<string, TraceValue>;
  stdout_len: number;
  /** Which picture of `memory` belongs to it. */
  memory?: number | null;
  rows: CalcRow[];
  test?: boolean;
  skip?: [number, number];
  loop?: "next" | "done";
  calls?: string;
  value?: { type: string; repr: string };
  exception?: string;
}

/** A value written where it stands, or an arrow to an object. */
export type MemoryCell = { text: string } | { to: number };

export interface MemoryObject {
  type: string;
  kind: string;
  size: number;
  cells: [string | null, MemoryCell][];
}

export interface MemoryPicture {
  frames: { name: string; names: [string, MemoryCell][] }[];
  objects: MemoryObject[];
  left_out: boolean;
}

export interface TraceResult {
  views: TraceView[];
  memory?: MemoryPicture[];
  stdout: string;
  truncated: boolean;
  error: { type: string; message: string; line: number | null } | null;
  explanation?: Explanation | null;
}

/** The sample solution in mixed pieces; `before` and `after` are what the starting code already has. */
export interface PuzzleData { before: string; after: string; pieces: string[]; trap: boolean }

export interface TableResult { cells: boolean[][]; count: "" | "few" | "many"; done: boolean }

export interface CheckResult {
  loaded: boolean;
  load_error: { type: string; message: string; line: number | null } | null;
  stdout: string;
  checks: { name: string; title: string; passed: boolean; message: string }[];
  passed: boolean;
  explanation?: Explanation | null;
}

export interface Verification {
  automatic: { state: string; checked?: string | null; examples: [number, number]; standard: [number, number] };
  sources: { state: string; claims: number; offline: number; web: number; runs: number; live: { checked: string | null; total: number; found: number; problems: number; not_compared: number } };
  independent: { state: string; latest: { date: string; by: string; verdict: string } | null };
  content_hash: string;
}

export interface FeedbackIn {
  chapter: string;
  section: string;
  title: string;
  clarity: string | null;
  difficulty: string | null;
  problems: string[];
  note: string;
}

export interface Feedback extends FeedbackIn {
  ts: string;
  content_hash: string;
  saves?: number;
  outdated: boolean;
}

export interface Note {
  id: number;
  created: string;
  updated: string;
  chapter: string;
  section: string;
  title: string;
  quote: string;
  nth: number;
  text: string;
}
export interface NoteListed extends Note { number: number | null; chapter_hu: string }
export interface Hit {
  title: string;
  chapter: string;
  number: number | null;
  chapter_hu: string;
  anchor: string;
  section: string;
  kind: "text" | "example" | "exercise" | "term" | "note";
  snippet: string;
}

export interface Backup {
  name: string;
  created: string;
  reason: string;
  size: number;
  counts: Record<string, number>;
}

export interface Step { kind: "situation" | "review" | "repeat" | "challenge" | "chapter"; chapter?: string; title: string; reason: string; link: string }
export interface SituationRow { situation: string; seed: number; title: string; chapter: string; number: number; new: boolean; tries: number; outcome: "open" | "solved" | "revealed"; ts: string }
export interface Coaching { steps: Step[]; fresh: number; ready: number; total: number; open: SituationRow | null; attempts: SituationRow[] }
export interface ReviewAbout { chapter: string; number: number; objective: string; text: string }
export interface RebuildRow { chapter: string; number: number | null; item: string; section: string | null; days: number; times: number; draft: string | null }
export interface ReviewPlan {
  questions: (ReviewAbout & { item: string; section: string | null; box: number; missed: boolean; lesson: string })[];
  waiting: number;
  practice: ReviewAbout | null;
  /** a solved exercise to write again; draft: the new version begun earlier */
  rebuild: RebuildRow | null;
  open: SituationRow | null;
  reviewed: number;
  next: string | null;
  boxes: number[];
  intervals: number[];
}
export interface ReviewResult { correct: boolean; due: string | null; box: number | null }
export interface SituationView extends SituationRow {
  id: string;
  item: string;
  kind: string;
  body: AstNode;
  starter: string;
  program: string | null; // a reading task: the program to follow
  example: { stdin?: string | null; call?: string | null; output: string; files?: Record<string, string>; encodings?: Record<string, string>; written?: Record<string, string | null>; stop?: string | null } | null;
  code: string | null;
  lesson: string | null; // null: there was no mistake in it
  solution: { code: string; output: string | null; why: AstNode } | null;
}
export interface ChallengeRow { challenge: string; seed: number; title: string; new: boolean; tries: number; hints: number; result: "open" | "alone" | "helped" | "revealed"; ts: string }
export interface ChallengeList {
  ready: number;
  fresh: number;
  total: number;
  needs: number[]; // chapters still to practise before the nearest locked one opens
  open: ChallengeRow | null;
  first: { alone: number; helped: number; revealed: number };
  attempts: ChallengeRow[];
}
export interface ChallengeView extends ChallengeRow {
  id: string;
  item: string;
  chapter: string;
  body: AstNode;
  example: { stdin: string; output: string };
  help: AstNode[];
  help_steps: number;
  mistakes: number;
  code: string | null;
  plan: string | null;
  trials: { stdin: string; expected: string; verdict: "right" | "wrong" | "undefined" }[];
  min_trials: number;
  review: { code: string; why: AstNode; tools: string[]; own_tools: string[]; mistakes: { why: string; caught: boolean }[] } | null;
}
export interface TrialResult { verdict: "right" | "wrong" | "almost" | "undefined" | "example"; catches: number }
/** What a test case of a chapter's task consists of: keyboard input, the starting values with their examples, a call,
 *  or the files next to the program, with the ones it writes. */
export interface TrialShape { stdin: boolean; values: Record<string, string | number>; call?: string[]; files?: GivenFile[]; writes?: string[]; own_words?: boolean }
/** `files`: null for one that is not there; `unsaid`: what the program does and the learner said nothing about ("" is the screen) */
export interface OwnCase { stdin: string; values: Record<string, string>; call: string; expected: string; catches?: number; files?: Record<string, string | null>; written?: Record<string, string>; unsaid?: string[] }
export interface CaseResult extends TrialResult { mistakes: number; off?: string[]; unsaid?: string[] }
export interface TrialRun { stdin: string; expected: string; passed: boolean; actual: string; error: { type: string; message: string; line: number | null } | null }
export interface SituationResult {
  passed: boolean;
  right: number;
  total: number;
  error?: string;
  almost?: boolean;
  mistake: string | null;
  failed: {
    stdin?: string;
    files?: Record<string, string>;
    written?: Record<string, string | null>;
    wrote?: Record<string, string | null>;
    stop?: string | null; // the message the program should stop itself with
    stopped?: string | null;
    values?: Record<string, unknown>;
    call?: string;
    shown: boolean;
    expected: string;
    actual: string;
    error: { type: string; message: string; line: number | null } | null;
    explanation: Explanation | null;
    almost: boolean;
  } | null;
}

export interface Mistake {
  chapter: string;
  number: number;
  item: string;
  kind: "check" | "prediction" | "exercise" | "exam" | "situation";
  label: string;
  objectives: string[];
  link: string;
  ts: string;
  times: number;
  sure: boolean;
  what: string[];
  shown: boolean;
  fixed: string | null;
  lesson: string;
  code: string;
  reviewable: boolean;
}

export interface MasterySide { p: number; n: number; right: number; level: "mastered" | "progressing" | "weak" | "no-evidence"; items: string[] }
export interface TestScore { done: boolean; answered: number; right: number; ts: string | null }
export interface Assessment {
  objectives: { id: string; text: string; theory: MasterySide; practice: MasterySide; transfer: MasterySide; status: "mastered" | "needs-situation" | "open"; own_work: { items: string[]; done: boolean } | null; writing: { done: boolean } | null; lasting: { since: string; done: boolean; due: string | null } | null; missing: ("theory" | "practice" | "situation" | "repair" | "writing" | "own-work")[]; repair_from: string | null }[];
  sections: { id: string; title: string; examples: number; tried: number; predictions: number; predicted_right: number; clarity: string | null; difficulty: string | null }[];
  tests: { items: string[]; skipped: boolean; pre: TestScore | null; post: TestScore | null; gain?: { pre: number; post: number; normalized: number | null } };
  model: { p_init: number; p_learn: number; p_slip: number; mastered: number; lasting_days: number };
}
