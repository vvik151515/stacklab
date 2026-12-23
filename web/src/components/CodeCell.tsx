import { useEffect, useRef, useState } from "react";
import { knobsOf, valueIn } from "../knobs";
import { capital } from "../labels";
import { api } from "../api";
import { params, useChapter } from "../chapter";
import { CodeLines } from "../highlight";
import { IconPlay, IconReset, IconStep } from "../icons";
import type { AstNode, RunResult, TraceResult } from "../types";
import { Editor } from "./Editor";
import { RunOutput } from "./Output";
import { Inline } from "./Blocks";
import { drawable, Flow } from "./Flow";
import { Guess, GuessResult } from "./Guess";
import { Lab } from "./Lab";
import { Tracer } from "./Tracer";
import { useWide, WideButton } from "./Wide";
import { StdinBox, usesInput } from "./Stdin";
import { useGiven } from "./Files";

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
    <span className="level" role="img" aria-label={`${n}. szint`} title={`${n}. nehézségi szint`}>
      {[1, 2, 3].map((k) => <i key={k} className={k <= n ? "on" : ""} />)}
    </span>
  );
}

export function CodeCell({ node }: { node: AstNode }) {
  const { chapter, index, record } = useChapter();
  const p = params(node);
  const id = p.id ?? "";
  const shown = chapter.names[id] ?? "példa";
  const original = node.text ?? "";
  const saved = chapter.progress.code[id];
  const [code, setCode] = useState(saved ?? original);
  const [editing, setEditing] = useState(saved !== undefined && saved !== original);
  const [busy, setBusy] = useState<"" | "run" | "trace">("");
  const [run, setRun] = useState<RunResult | null>(null);
  const [trace, setTrace] = useState<TraceResult | null>(null);
  const [hot, setHot] = useState<Set<number>>(new Set());
  const [guess, setGuess] = useState<string | null>(null); // null: the learner did not ask to predict
  const [guessed, setGuessed] = useState<string | null>(null); // the prediction the last run is compared with
  const timer = useRef<number>(0);
  const expected = index.outputs[id];
  const expectError = p.expect === "error";
  const explain = explainLines(index.explains[id]);
  const edited = code !== original;
  const given = index.inputs[id];
  const [stdin, setStdin] = useState(given ?? "");
  const needsInput = given !== undefined || usesInput(code);
  const beside = useGiven(id);
  const [wide, setWide] = useWide();
  const [drawn, setDrawn] = useState(p.flow === "open");
  const [trying, setTrying] = useState<string | null>(null); // the code with the values of the experiment

  useEffect(() => {
    window.clearTimeout(timer.current);
    if (!id || code === (saved ?? original)) return;
    timer.current = window.setTimeout(() => api.saveCode(chapter.id, id, code), 600);
  }, [code, id, chapter.id, saved, original]);

  const predictsError = expectError && !edited;
  const change = (text: string) => { setCode(text); setGuessed(null); };
  const predict = () => { setGuess(""); setGuessed(null); setRun(null); setTrace(null); };
  const doRun = async () => {
    if (guess !== null && guess.trim() === "") return; // Ctrl+Enter before anything was written down
    setBusy("run");
    setTrace(null);
    try {
      const r = await api.run(code, { chapter: chapter.id, data: p.data, stdin, files: beside.files });
      setRun(r);
      setGuessed(guess);
      setGuess(null);
      record(id, "run", { exit_code: r.exit_code, edited, ...(guess !== null && { guess }) });
    } finally {
      setBusy("");
    }
  };
  const doTrace = async () => {
    setBusy("trace");
    setRun(null);
    setGuessed(null);
    try {
      setTrace(await api.trace(code, stdin, { chapter: chapter.id, data: p.data, files: beside.files }));
    } finally {
      setBusy("");
    }
  };

  return (
    <section className={wide ? "cell wide" : "cell"} id={id ? `kod-${id}` : undefined} aria-label={shown}>
      <div className="cell-head">
        <span className="label">
          <b>{capital(shown)}</b>
          {p.level && <Level n={Number(p.level)} />}
          {expectError && <span className="tag">hibát mutat</span>}
          {edited && <span className="tag">módosítva</span>}
        </span>
        <span className="btn-row">
          <WideButton wide={wide} onToggle={setWide} />
          {!editing && <button className="btn quiet" onClick={() => setEditing(true)}>Szerkesztés</button>}
          {edited && (
            <button className="btn quiet" onClick={() => { change(original); setRun(null); setTrace(null); api.saveCode(chapter.id, id, original); }}>
              <IconReset /> Eredeti
            </button>
          )}
        </span>
      </div>
      {!trace && beside.box}
      {trace ? (
        <Tracer code={code} trace={trace} flow={drawn} memory={p.memory === "open"} />
      ) : editing ? (
        <Editor value={code} onChange={change} onRun={doRun} label={`${shown}, kód`} minLines={Math.min(original.split("\n").length, 12)} />
      ) : trying === null && (
        <CodeLines code={code} hot={hot} />
      )}
      {p.vary && !edited && !trace && !editing && guess === null && <Lab code={original} vary={p.vary} stdin={stdin} files={beside.files} flow={drawn} onCode={(c) => { setTrying(c); setRun(null); setGuessed(null); }} />}
      {drawn && !trace && trying === null && guess === null && <Flow source={code} onLine={(l) => setHot(new Set(l === null ? [] : [l]))} />}
      {needsInput && !trace && <StdinBox value={stdin} onChange={setStdin} />}
      {guess !== null && <Guess id={id} value={guess} onChange={setGuess} error={predictsError} edited={edited} />}
      <div className="cell-foot">
        <button className="btn primary" onClick={doRun} disabled={busy !== "" || (guess !== null && guess.trim() === "")}>
          <IconPlay /> {busy === "run" ? "Fut…" : guess !== null ? "Futtatás és összevetés" : "Futtatás"}
        </button>
        {guess !== null ? (
          <button className="btn quiet" onClick={() => setGuess(null)} disabled={busy !== ""}>Mégsem</button>
        ) : (
          <>
            {!trace && <button className="btn" onClick={predict} disabled={busy !== ""}>Előbb megjósolom</button>}
            <button className="btn" onClick={trace ? () => setTrace(null) : doTrace} disabled={busy !== ""}>
              <IconStep /> {trace ? "Vissza a kódhoz" : busy === "trace" ? "Rögzítés…" : "Lépésenként"}
            </button>
          </>
        )}
        {!trace && guess === null && drawable(code) && <button className="btn quiet" aria-pressed={drawn} onClick={() => setDrawn(!drawn)}>Folyamatábra</button>}
        {editing && <span className="small muted">Ctrl+Enter: futtatás</span>}
      </div>
      {expected !== undefined && !edited && <div className="print-only printed-output"><div className="small muted">{expectError ? "A hiba, amellyel leáll" : "Kimenet"}</div><pre>{expected}</pre></div>}
      {run && guessed !== null && <GuessResult guess={guessed} run={run} error={predictsError} onTrace={doTrace} />}
      {run && <RunOutput result={run} expected={guessed !== null || edited || beside.changed || stdin !== (given ?? "") ? undefined : expected} expectError={guessed === null && predictsError} />}
      {explain.length > 0 && guess === null && (
        <details className="reveal" style={{ margin: 0, padding: "0.5rem 1rem 0.3rem" }} open={!expectError && explain.length <= 6}>
          <summary>{edited || trying !== null ? "Soronként, az eredeti példához" : expectError ? "Soronként (előbb futtasd, és olvasd el az üzenetet)" : "Soronként"}</summary>
          {(edited || trying !== null) && <p className="small muted">{edited ? "A kódot átírtad. Ez a magyarázat az eredetihez tartozik, a sorszámok is ahhoz igazodnak." : `Ez a magyarázat az eredeti értékhez tartozik: ${knobsOf(p.vary).map((k) => `${k.name} = ${valueIn(original, k.name)}`).join(", ")}. A most beállítottat fent, a kód alatt követheted.`}</p>}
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

