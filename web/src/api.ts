import type { Assessment, Backup, CaseResult, ChallengeList, ChallengeView, Chapter, CheckResult, Coaching, DocsStatus, Feedback, FeedbackIn, GivenFile, Hit, Knowledge, Library, Mistake, Note, NoteListed, OwnCase, ProfileInfo, ProfileList, PuzzleData, ReviewPlan, ReviewResult, RunResult, SituationResult, SituationView, TableResult, TraceResult, TrialResult, TrialRun } from "./types";

const token = document.querySelector<HTMLMetaElement>('meta[name="stacklab-token"]')?.content ?? "";

// The learner this page works for; every request names them, so two tabs can serve two learners.
let profile = "";
export function setProfile(id: string) { profile = id; }

/** What the server needs of a test case; `catches` stays on the page. */
const sentCase = ({ stdin, values, call, expected, files, written, unsaid }: OwnCase) => ({ stdin, values, call, expected, files, written, unsaid });

async function call<T>(path: string, init: RequestInit = {}): Promise<T> {
  const res = await fetch(`/api/${path}`, {
    ...init,
    headers: { "Content-Type": "application/json", "X-StackLab-Token": token, "X-StackLab-Profile": profile, ...(init.headers ?? {}) },
  });
  if (res.status === 428) window.dispatchEvent(new Event("profile-needed"));
  if (!res.ok) {
    const detail = await res.json().catch(() => ({ detail: res.statusText }));
    throw new Error(typeof detail.detail === "string" ? detail.detail : `HTTP ${res.status}`);
  }
  return (await res.json()) as T;
}

const post = <T>(path: string, body: unknown) => call<T>(path, { method: "POST", body: JSON.stringify(body) });
const put = <T>(path: string, body: unknown) => call<T>(path, { method: "PUT", body: JSON.stringify(body) });

export const api = {
  profiles: () => call<ProfileList>("profiles"),
  createProfile: (name: string) => post<ProfileInfo>("profiles", { name }),
  openProfile: (id: string) => post<ProfileInfo>(`profiles/${id}/open`, {}),
  renameProfile: (id: string, name: string) => put<ProfileInfo>(`profiles/${id}`, { name }),
  deleteProfile: (id: string) => call<ProfileInfo>(`profiles/${id}`, { method: "DELETE" }),
  undeleteProfile: (id: string) => post<ProfileInfo>(`profiles-deleted/${id}/restore`, {}),
  purgeProfile: (id: string) => call<{ status: string }>(`profiles-deleted/${id}`, { method: "DELETE" }),
  importProfile: (file: File) => call<ProfileInfo>("profiles/import", { method: "POST", body: file, headers: { "Content-Type": "application/octet-stream" } }),
  profileExportUrl: (id: string) => `/api/profile-export/${id}?t=${token}`,
  reset: (body: { scope: "item" | "chapter" | "knowledge" | "everything"; chapter?: string; items?: string[] }) => post<{ before: string }>("reset", body),
  knowledge: () => call<Knowledge>("knowledge"),
  next: () => call<Coaching>("next"),
  review: () => call<ReviewPlan>("review"),
  answerReview: (chapter: string, item: string, choice: number[], confidence: string | null) => post<ReviewResult>("review", { chapter, item, choice, confidence }),
  docs: () => call<DocsStatus>("docs"),
  downloadDocs: () => post<DocsStatus>("docs", {}),
  removeDocs: () => call<DocsStatus>("docs", { method: "DELETE" }),
  mistakes: () => call<{ rows: Mistake[]; open: number }>("mistakes"),
  saveLesson: (chapter: string, item: string, text: string) => post<{ status: string }>("mistakes/lesson", { chapter, item, text }),
  drawSituation: (objective?: string) => post<{ situation: string; seed: number }>(`situations/draw${objective ? `?objective=${encodeURIComponent(objective)}` : ""}`, {}),
  situation: (id: string, seed: number | string) => call<SituationView>(`situations/${encodeURIComponent(id)}/${seed}`),
  checkSituation: (id: string, seed: number, code: string) => post<SituationResult>(`situations/${encodeURIComponent(id)}/${seed}/check`, { code }),
  challenges: () => call<ChallengeList>("challenges"),
  drawChallenge: () => post<{ challenge: string; seed: number }>("challenges/draw", {}),
  challenge: (id: string, seed: number | string) => call<ChallengeView>(`challenges/${encodeURIComponent(id)}/${seed}`),
  challengeTrial: (id: string, seed: number, stdin: string, expected: string) => post<TrialResult>(`challenges/${encodeURIComponent(id)}/${seed}/trial`, { stdin, expected }),
  challengeTrials: (id: string, seed: number, code: string) => post<TrialRun[]>(`challenges/${encodeURIComponent(id)}/${seed}/trials`, { code }),
  challengeHint: (id: string, seed: number) => post<ChallengeView>(`challenges/${encodeURIComponent(id)}/${seed}/hint`, {}),
  checkChallenge: (id: string, seed: number, code: string) => post<SituationResult>(`challenges/${encodeURIComponent(id)}/${seed}/check`, { code }),
  revealChallenge: (id: string, seed: number) => post<ChallengeView>(`challenges/${encodeURIComponent(id)}/${seed}/reveal`, {}),
  revealSituation: (id: string, seed: number) => post<SituationView>(`situations/${encodeURIComponent(id)}/${seed}/reveal`, {}),
  library: () => call<Library>("library"),
  chapter: (id: string) => call<Chapter>(`chapters/${encodeURIComponent(id)}`),
  run: (code: string, opts: { chapter?: string; data?: string; stdin?: string; files?: GivenFile[] } = {}) => post<RunResult>("run", { code, ...opts }),
  planTrial: (cid: string, id: string, c: OwnCase) => post<CaseResult>(`plan/${cid}/${encodeURIComponent(id)}/trial`, sentCase(c)),
  planRun: (cid: string, id: string, code: string, cases: OwnCase[]) => post<TrialRun[]>(`plan/${cid}/${encodeURIComponent(id)}/run`, { code, trials: cases.map(sentCase) }),
  puzzle: (cid: string, id: string) => call<PuzzleData>(`puzzle/${encodeURIComponent(cid)}/${encodeURIComponent(id)}`),
  checkPuzzle: (cid: string, id: string, placed: { text: string; depth: number }[], data?: string) =>
    post<{ result: CheckResult; right: number }>(`puzzle/${encodeURIComponent(cid)}/${encodeURIComponent(id)}`, { placed, data }),
  checkTable: (cid: string, id: string, rows: string[][]) => post<TableResult>(`table/${encodeURIComponent(cid)}/${encodeURIComponent(id)}`, { rows }),
  trace: (code: string, stdin = "", files: { chapter?: string; data?: string; files?: GivenFile[] } = {}) => post<TraceResult>("trace", { code, stdin, ...files }),
  check: (chapter: string, exercise: string, code: string, data?: string) =>
    post<CheckResult>(`check/${encodeURIComponent(chapter)}/${encodeURIComponent(exercise)}`, { code, data }),
  startFolder: (chapter: string, exercise: string, path: string) =>
    post<{ folder: string }>(`folder/${encodeURIComponent(chapter)}/${encodeURIComponent(exercise)}`, { code: path }),
  rebuild: (chapter: string, exercise: string, code: string, data?: string) =>
    post<CheckResult>(`rebuild/${encodeURIComponent(chapter)}/${encodeURIComponent(exercise)}`, { code, data }),
  event: (chapter: string, item: string, kind: string, payload: Record<string, unknown> = {}) =>
    post<{ status: string }>("events", { chapter, item, kind, payload }),
  saveCode: (chapter: string, item: string, source: string) => put("code", { chapter, item, source }),
  savePosition: (chapter: string, anchor: string) => put("position", { chapter, anchor }),
  feedback: (chapter: string) => call<{ sections: Record<string, Feedback> }>(`feedback/${encodeURIComponent(chapter)}`),
  feedbackAll: () => call<{ sections: Feedback[]; text: string }>("feedback"),
  saveFeedback: (body: FeedbackIn) => put<Feedback>("feedback", body),
  search: (q: string) => call<{ hits: Hit[]; loose: boolean }>(`search?q=${encodeURIComponent(q)}`),
  notes: (chapter: string) => call<{ notes: Note[] }>(`notes?chapter=${encodeURIComponent(chapter)}`),
  allNotes: () => call<{ notes: NoteListed[]; text: string }>("notes"),
  addNote: (body: { chapter: string; section: string; title: string; quote?: string; nth?: number; text?: string }) => post<Note>("notes", body),
  editNote: (id: number, text: string) => put<Note>(`notes/${id}`, { text }),
  deleteNote: (id: number) => call<{ status: string }>(`notes/${id}`, { method: "DELETE" }),
  assessment: (cid: string) => call<Assessment>(`assessment/${encodeURIComponent(cid)}`),
  takeTest: (cid: string, phase: "pre" | "post", answers: Record<string, number[]>) =>
    post<{ right: number; total: number; results: Record<string, boolean> }>(`tests/${encodeURIComponent(cid)}/${phase}`, { answers }),
  backups: () => call<{ backups: Backup[]; folder: string }>("backups"),
  makeBackup: () => post<Backup>("backups", {}),
  restoreBackup: (name: string) => post<{ restored: string; before: string | null }>(`backups/${encodeURIComponent(name)}/restore`, {}),
  viz: <T>(kind: string, body: unknown) => post<T>(`viz/${kind}`, body),
  asset: (chapter: string, rel: string) => `/api/assets/${encodeURIComponent(chapter)}/${rel}?t=${token}`,
  exportUrl: (chapter: string) => `/api/export/${encodeURIComponent(chapter)}.docx?t=${token}`,
  token,
};
