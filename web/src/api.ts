import type { Assessment, Backup, Chapter, CheckResult, Feedback, FeedbackIn, Library, RunResult, TraceResult } from "./types";

const token = document.querySelector<HTMLMetaElement>('meta[name="stacklab-token"]')?.content ?? "";

async function call<T>(path: string, init: RequestInit = {}): Promise<T> {
  const res = await fetch(`/api/${path}`, {
    ...init,
    headers: { "Content-Type": "application/json", "X-StackLab-Token": token, ...(init.headers ?? {}) },
  });
  if (!res.ok) {
    const detail = await res.json().catch(() => ({ detail: res.statusText }));
    throw new Error(typeof detail.detail === "string" ? detail.detail : `HTTP ${res.status}`);
  }
  return (await res.json()) as T;
}

const post = <T>(path: string, body: unknown) => call<T>(path, { method: "POST", body: JSON.stringify(body) });
const put = <T>(path: string, body: unknown) => call<T>(path, { method: "PUT", body: JSON.stringify(body) });

export const api = {
  library: () => call<Library>("library"),
  chapter: (id: string) => call<Chapter>(`chapters/${encodeURIComponent(id)}`),
  run: (code: string, opts: { chapter?: string; data?: string; stdin?: string } = {}) => post<RunResult>("run", { code, ...opts }),
  trace: (code: string, stdin = "") => post<TraceResult>("trace", { code, stdin }),
  check: (chapter: string, exercise: string, code: string, data?: string) =>
    post<CheckResult>(`check/${encodeURIComponent(chapter)}/${encodeURIComponent(exercise)}`, { code, data }),
  event: (chapter: string, item: string, kind: string, payload: Record<string, unknown> = {}) =>
    post<{ status: string }>("events", { chapter, item, kind, payload }),
  saveCode: (chapter: string, item: string, source: string) => put("code", { chapter, item, source }),
  savePosition: (chapter: string, anchor: string) => put("position", { chapter, anchor }),
  feedback: (chapter: string) => call<{ sections: Record<string, Feedback> }>(`feedback/${encodeURIComponent(chapter)}`),
  feedbackAll: () => call<{ sections: Feedback[]; text: string }>("feedback"),
  saveFeedback: (body: FeedbackIn) => put<Feedback>("feedback", body),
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
