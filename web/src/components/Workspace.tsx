import { useEffect, useMemo, useRef, useState } from "react";
import { capital, jumpLabel, numbered } from "../labels";
import { api } from "../api";
import { ChapterContext, earlierWork, params, useChapter as useChapterCtx } from "../chapter";
import { IconCheck, IconPlay, IconReset, IconStep } from "../icons";
import { navigate } from "../router";
import type { AstNode, CheckResult, RunResult, TraceResult } from "../types";
import { Blocks } from "./Blocks";
import { explainLines } from "./CodeCell";
import { Editor } from "./Editor";
import { StdinBox, usesInput } from "./Stdin";
import { useGiven } from "./Files";
import { ErrorExplanation, RunOutput } from "./Output";
import { Tracer } from "./Tracer";
import { ChapterError, collect, useChapterData } from "./useChapterData";
import { Inline } from "./Blocks";

interface Item { id: string; kind: "example" | "exercise"; node: AstNode; label: string }

/** Content | editor | state and output, side by side, for one example or exercise at a time. */
export function Workspace({ id, item }: { id: string; item?: string }) {
  const { ctx, error } = useChapterData(id);
  const items = useMemo<Item[]>(() => {
    if (!ctx) return [];
    const ex = collect(ctx.chapter.body, (n) => n.type === "code" && n.attrs?.lang === "python" && Boolean(params(n).id) && !params(n).starter && !params(n).solves);
    const tasks = collect(ctx.chapter.body, (n) => n.type === "directive" && n.attrs?.name === "exercise");
    return [
      ...tasks.map((n) => ({ id: params(n).id, kind: "exercise" as const, node: n, label: jumpLabel(n, ctx.chapter.names[params(n).id]) })),
      ...ex.map((n) => ({ id: params(n).id, kind: "example" as const, node: n, label: `${ctx.chapter.names[params(n).id]}: ${(n.text ?? "").split("\n")[0].slice(0, 50)}` })),
    ];
  }, [ctx]);
  const current = items.find((i) => i.id === item) ?? items[0];

  if (error) return <ChapterError id={id} error={error} />;
  if (!ctx) return <div className="loading">Betöltés…</div>;
  return (
    <ChapterContext.Provider value={ctx}>
      <div className="ws">
        <header className="ws-bar">
          <b>{numbered(ctx.chapter.path.number, ctx.chapter.meta.title ?? "")}</b>
          <label className="small">
            <span className="sr-only">Elem</span>
            <select value={current?.id} onChange={(e) => navigate(`/munkafelulet/${id}/${e.target.value}`)}>
              <optgroup label="Feladatok">{items.filter((i) => i.kind === "exercise").map((i) => <option key={i.id} value={i.id}>{i.label}</option>)}</optgroup>
              <optgroup label="Példák">{items.filter((i) => i.kind === "example").map((i) => <option key={i.id} value={i.id}>{i.label}</option>)}</optgroup>
            </select>
          </label>
        </header>
        {current ? <Bench key={current.id} item={current} /> : <p className="loading">Ebben a fejezetben nincs futtatható elem.</p>}
      </div>
    </ChapterContext.Provider>
  );
}

function Bench({ item }: { item: Item }) {
  const ctx = useChapterCtx();
  const { chapter, index, record } = ctx;
  const p = params(item.node);
  const earlier = earlierWork(ctx, p.follows);
  const original = item.kind === "example" ? item.node.text ?? "" : earlier.code ?? index.starters[item.id] ?? "";
  const [code, setCode] = useState(chapter.progress.code[item.id] ?? original);
  const [run, setRun] = useState<RunResult | null>(null);
  const [trace, setTrace] = useState<TraceResult | null>(null);
  const [check, setCheck] = useState<CheckResult | null>(null);
  const [busy, setBusy] = useState(false);
  const [stdin, setStdin] = useState(index.inputs[item.id] ?? "");
  const beside = useGiven(item.id);
  const saved = useRef(chapter.progress.code[item.id] ?? original);
  const checkable = item.kind === "exercise" && Boolean(p.check) && chapter.checks.includes(p.check);

  useEffect(() => {
    if (code === saved.current) return;
    const t = window.setTimeout(() => {
      saved.current = code;
      api.saveCode(chapter.id, item.id, code).catch(() => { saved.current = ""; });
    }, 600);
    return () => window.clearTimeout(t);
  }, [code, chapter, item.id]);

  const act = async (what: "run" | "trace" | "check") => {
    setBusy(true);
    try {
      if (what === "run") { const r = await api.run(code, { chapter: chapter.id, data: p.data, stdin, files: beside.files }); setRun(r); setTrace(null); setCheck(null); record(item.id, "run", { exit_code: r.exit_code }); }
      if (what === "trace") { setTrace(await api.trace(code, stdin, { chapter: chapter.id, data: p.data, files: beside.files })); setRun(null); setCheck(null); }
      if (what === "check") { setCheck(await api.check(chapter.id, item.id, code, p.data)); setRun(null); setTrace(null); }
    } finally {
      setBusy(false);
    }
  };
  const explain = explainLines(index.explains[item.id]);

  return (
    <div className="ws-grid">
      <section className="ws-pane ws-content" aria-label="Leírás">
        <h2>{capital(chapter.names[item.id] ?? "")}</h2>
        {!earlier.reached && <p className="small">Ez a feladat a {chapter.names[p.follows]} megoldására épül. Előbb azt oldd meg, és itt a saját kódodból folytathatod.</p>}
        {item.kind === "exercise" ? <div className="article"><Blocks nodes={item.node.children ?? []} /></div> : (
          <>
            {explain.length > 0 ? (
              <ol className="explain-list">{explain.map((e, k) => <li key={k}><span className="lines">{e.from ? `${e.from}.` : ""}</span><span><Inline nodes={e.body} /></span></li>)}</ol>
            ) : <p className="muted">Ehhez a példához nincs soronkénti magyarázat.</p>}
            {index.outputs[item.id] !== undefined && (<><h3>Várt kimenet</h3><pre className="stdout-box">{index.outputs[item.id]}</pre></>)}
          </>
        )}
      </section>
      <section className="ws-pane ws-editor" aria-label="Szerkesztő">
        {beside.box}
        <Editor value={code} onChange={setCode} onRun={() => act(checkable ? "check" : "run")} label={`${chapter.names[item.id]}, kód`} minLines={18} />
        {usesInput(code) && <StdinBox value={stdin} onChange={setStdin} />}
        <div className="cell-foot">
          {checkable && <button className="btn primary" onClick={() => act("check")} disabled={busy}><IconCheck /> Ellenőrzés</button>}
          <button className={checkable ? "btn" : "btn primary"} onClick={() => act("run")} disabled={busy}><IconPlay /> Futtatás</button>
          <button className="btn" onClick={() => act("trace")} disabled={busy}><IconStep /> Lépésenként</button>
          {code !== original && <button className="btn quiet" onClick={() => setCode(original)}><IconReset /> Eredeti</button>}
          <span className="small muted">Ctrl+Enter</span>
        </div>
      </section>
      <section className="ws-pane ws-state" aria-label="Állapot és kimenet">
        {trace ? <Tracer code={code} trace={trace} /> : run ? (
          <RunOutput result={run} expected={item.kind === "example" && code === original && !beside.changed ? index.outputs[item.id] : undefined} />
        ) : check ? (
          <div className="output">
            <span className={`verdict ${check.passed ? "ok" : "bad"}`}>{check.passed ? "✓ Minden ellenőrzés sikeres" : "✗ Van még javítanivaló"}</span>
            <ul className="results" style={{ paddingLeft: 0 }}>
              {check.checks.map((c) => <li key={c.name} className={c.passed ? "pass" : "fail"}><span className="mark">{c.passed ? "✓" : "✗"}</span><span>{c.title}{c.message && <div className="msg">{c.message}</div>}</span></li>)}
            </ul>
            {check.load_error && <pre>{check.load_error.type}: {check.load_error.message}</pre>}
            {check.explanation && <ErrorExplanation e={check.explanation} />}
          </div>
        ) : (
          <p className="muted" style={{ padding: "1rem" }}>Futtasd a kódot, vagy kövesd lépésenként: itt jelenik meg a kimenet, a változók és a hívási verem.</p>
        )}
      </section>
    </div>
  );
}


