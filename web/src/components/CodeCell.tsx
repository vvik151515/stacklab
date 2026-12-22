import { useEffect, useRef, useState } from "react";
import { api } from "../api";
import { params, useChapter } from "../chapter";
import { CodeLines } from "../highlight";
import { IconPlay, IconReset, IconStep } from "../icons";
import type { AstNode, RunResult, TraceResult } from "../types";
import { Editor } from "./Editor";
import { RunOutput } from "./Output";
import { Inline } from "./Blocks";
import { Tracer } from "./Tracer";
import { StdinBox, usesInput } from "./Stdin";

interface ExplainLine { from: number; to: number; body: AstNode[] }

/** Reads "L3: …" and "L3-5: …" items of an explain block. */
export function explainLines(node: AstNode | undefined): ExplainLine[] {
  const list = node?.children?.find((c) => c.type === "bullet_list" || c.type === "ordered_list");
  return (list?.children ?? []).map((item) => {
    const para = item.children?.[0];
    const first = para?.children?.[0];
    const m = first?.type === "text" ? /^L(\d+)(?:\s*[-–]\s*(\d+))?:\s*/.exec(first.text ?? "") : null;
    if (!m || !para) return { from: 0, to: 0, body: para?.children ?? [] };
    const rest = [{ ...first!, text: (first!.text ?? "").slice(m[0].length) }, ...(para.children ?? []).slice(1)];
    return { from: Number(m[1]), to: Number(m[2] ?? m[1]), body: rest };
  });
}

export function Level({ n }: { n: number }) {
  return (
    <span className="level" aria-label={`${n}. szint`} title={`${n}. nehézségi szint`}>
      {[1, 2, 3].map((k) => <i key={k} className={k <= n ? "on" : ""} />)}
    </span>
  );
}

export function CodeCell({ node }: { node: AstNode }) {
  const { chapter, index, record } = useChapter();
  const p = params(node);
  const id = p.id ?? "";
  const original = node.text ?? "";
  const saved = chapter.progress.code[id];
  const [code, setCode] = useState(saved ?? original);
  const [editing, setEditing] = useState(saved !== undefined && saved !== original);
  const [busy, setBusy] = useState<"" | "run" | "trace">("");
  const [run, setRun] = useState<RunResult | null>(null);
  const [trace, setTrace] = useState<TraceResult | null>(null);
  const [hot, setHot] = useState<Set<number>>(new Set());
  const timer = useRef<number>(0);
  const expected = index.outputs[id];
  const expectError = p.expect === "error";
  const explain = explainLines(index.explains[id]);
  const edited = code !== original;
  const given = index.inputs[id];
  const [stdin, setStdin] = useState(given ?? "");
  const needsInput = given !== undefined || usesInput(code);

  useEffect(() => {
    window.clearTimeout(timer.current);
    if (!id || code === (saved ?? original)) return;
    timer.current = window.setTimeout(() => api.saveCode(chapter.id, id, code), 600);
  }, [code, id, chapter.id, saved, original]);

  const doRun = async () => {
    setBusy("run");
    setTrace(null);
    try {
      const r = await api.run(code, { chapter: chapter.id, data: p.data, stdin });
      setRun(r);
      record(id, "run", { exit_code: r.exit_code, edited });
    } finally {
      setBusy("");
    }
  };
  const doTrace = async () => {
    setBusy("trace");
    setRun(null);
    try {
      setTrace(await api.trace(code, stdin));
    } finally {
      setBusy("");
    }
  };

  return (
    <section className="cell" id={id ? `kod-${id}` : undefined} aria-label={`Kódpélda ${id}`}>
      <div className="cell-head">
        <span className="label">
          <b>{id}</b>
          {p.level && <Level n={Number(p.level)} />}
          {expectError && <span className="tag">hibát mutat</span>}
          {edited && <span className="tag">módosítva</span>}
        </span>
        <span className="btn-row">
          {!editing && <button className="btn quiet" onClick={() => setEditing(true)}>Szerkesztés</button>}
          {edited && (
            <button className="btn quiet" onClick={() => { setCode(original); setRun(null); setTrace(null); api.saveCode(chapter.id, id, original); }}>
              <IconReset /> Eredeti
            </button>
          )}
        </span>
      </div>
      {trace ? (
        <Tracer code={code} trace={trace} />
      ) : editing ? (
        <Editor value={code} onChange={setCode} onRun={doRun} label={`${id} kódja`} minLines={Math.min(original.split("\n").length, 12)} />
      ) : (
        <CodeLines code={code} hot={hot} />
      )}
      {needsInput && !trace && <StdinBox value={stdin} onChange={setStdin} />}
      <div className="cell-foot">
        <button className="btn primary" onClick={doRun} disabled={busy !== ""}>
          <IconPlay /> {busy === "run" ? "Fut…" : "Futtatás"}
        </button>
        <button className="btn" onClick={trace ? () => setTrace(null) : doTrace} disabled={busy !== ""}>
          <IconStep /> {trace ? "Vissza a kódhoz" : busy === "trace" ? "Rögzítés…" : "Lépésenként"}
        </button>
        {editing && <span className="small muted">Ctrl+Enter: futtatás</span>}
      </div>
      {run && <RunOutput result={run} expected={edited || stdin !== (given ?? "") ? undefined : expected} expectError={!edited && expectError} />}
      {explain.length > 0 && (
        <details className="reveal" style={{ margin: 0, padding: "0.5rem 1rem 0.3rem" }} open={explain.length <= 6}>
          <summary>Soronként</summary>
          <ol className="explain-list reveal-body">
            {explain.map((e, k) => (
              <li
                key={k}
                onMouseEnter={() => setHot(new Set(Array.from({ length: e.to - e.from + 1 }, (_, j) => e.from + j)))}
                onMouseLeave={() => setHot(new Set())}
              >
                <span className="lines">{e.from ? (e.from === e.to ? `${e.from}.` : `${e.from}–${e.to}.`) : ""}</span>
                <span><Inline nodes={e.body} /></span>
              </li>
            ))}
          </ol>
        </details>
      )}
    </section>
  );
}

