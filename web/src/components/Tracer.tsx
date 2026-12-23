import { useCallback, useEffect, useMemo, useState } from "react";
import { CodeLines } from "../highlight";
import { IconBack, IconFirst, IconLast, IconStep } from "../icons";
import { FRAME, KIND, lineMarks, skipReason, stepNote } from "../labels";
import type { CalcRow, TraceResult, TraceValue } from "../types";
import { drawable, Flow } from "./Flow";
import { Memory } from "./Memory";
import { ErrorExplanation } from "./Output";

function Value({ v, before }: { v: TraceValue; before?: string }) {
  return (
    <td>
      {before !== undefined && <><span className="sr-only">előtte: </span><s>{before}</s> <span aria-hidden="true">→</span> </>}
      {v.repr}
      {v.same && <div className="same">ugyanaz a {KIND[v.type] ?? "objektum"}: {v.same.join(", ")}</div>}
    </td>
  );
}

/** How Python got the value of the line: one operation per row, in the order they really happened. */
export function Calculation({ rows }: { rows: CalcRow[] }) {
  if (rows.length === 0) return null;
  return (
    <>
      <h4>Így számolta ki</h4>
      <ol className="calc">
        {rows.map((r, k) => r.skipped !== undefined ? (
          <li key={k} className="left-out"><code>{r.skipped}</code><span>kimaradt: {skipReason(r.why)}</span></li>
        ) : (
          <li key={k} className={r.failed ? "stuck" : ""}>
            <code>{r.expr}</code>
            {r.failed ? <span>itt akadt el</span> : r.value === null ? <span>kiírja</span> : <span className="gives"><span role="img" aria-label="eredménye">=</span> <code>{r.value}</code></span>}
          </li>
        ))}
      </ol>
    </>
  );
}

/** Plays back a recorded run. Stepping back is replaying the recording, nothing is re-run. */
export function Tracer({ code, trace, flow = false, memory = false }: { code: string; trace: TraceResult; flow?: boolean; memory?: boolean }) {
  const [drawn, setDrawn] = useState(flow);
  const [arrows, setArrows] = useState(memory);
  const [i, setI] = useState(0);
  const n = trace.views.length;
  const at = Math.min(i, n - 1);
  const view = trace.views[at];
  const prev = at > 0 ? trace.views[at - 1] : undefined;
  const go = useCallback((to: number) => setI(Math.max(0, Math.min(n - 1, to))), [n]);
  // biome-ignore lint/correctness/useExhaustiveDependencies: a new recording starts from its first step
  useEffect(() => setI(0), [trace]);
  const marks = useMemo(() => lineMarks(trace.views, at), [trace, at]);

  // a name is new when the same call did not have it one view earlier
  const fresh = (k: string) => view.phase !== "into" && !(prev && prev.function === view.function && k in prev.locals);

  const onKey = (e: React.KeyboardEvent) => {
    if (e.key === "ArrowRight") (go(at + 1), e.preventDefault());
    if (e.key === "ArrowLeft") (go(at - 1), e.preventDefault());
    if (e.key === "Home") (go(0), e.preventDefault());
    if (e.key === "End") (go(n - 1), e.preventDefault());
  };

  if (!view)
    return (
      <div className="output">
        {trace.error && <div className="verdict bad">A program el sem indult: {trace.error.type}: {trace.error.message}</div>}
        {trace.explanation && <ErrorExplanation e={trace.explanation} />}
      </div>
    );

  const picture = view.memory == null ? undefined : trace.memory?.[view.memory];
  const changed = (k: string) => k in view.before || fresh(k);
  // the picture shows every value already; next to it only what this line changed is worth a row
  const pictured = arrows && picture !== undefined;
  const vars = Object.entries(view.locals).filter(([k]) => !pictured || changed(k));
  const globals = pictured ? [] : Object.entries(view.globals ?? {});
  const note = stepNote(view, code);
  return (
    // biome-ignore lint/a11y/noStaticElementInteractions: the arrow keys work anywhere in it, the buttons do the same
    <div onKeyDown={onKey}>
      <div className="tracer">
        <CodeLines code={code} current={view.line} errLine={view.exception ? view.line : null} marks={marks} />
        <div className="state" aria-live="polite">
          <div className={`event-note ${view.exception ? "exc" : ""}`}>
            <b>{view.line}. sor{view.exception ? "" : view.phase === "into" ? " elkezdődött" : " lefutott"}.</b> {note}
          </div>
          <Calculation rows={view.rows} />
          {view.stack.length > 1 && (
            <>
              <h4>Hol tart a program?</h4>
              <div className="stack">{view.stack.map((f, k) => <span key={k}>{FRAME[f] ?? f}</span>)}</div>
            </>
          )}
          {(!pictured || vars.length > 0) && (
            <h4>{pictured ? "Ezt változtatta meg" : view.function === "<modul>" ? "Változók a sor után" : `Helyi változók: ${FRAME[view.function] ?? view.function}`}</h4>
          )}
          {vars.length === 0 ? (
            !pictured && <p className="small muted">Még nincs változó.</p>
          ) : (
            <table className="vars">
              <tbody>
                {vars.map(([k, v]) => (
                  <tr key={`${at}-${k}`} className={changed(k) ? "changed" : ""}>
                    <td>{k}</td>
                    <td className="type">{v.type}</td>
                    <Value v={v} before={view.before[k]} />
                  </tr>
                ))}
              </tbody>
            </table>
          )}
          {globals.length > 0 && (
            <>
              <h4>A főprogram változói</h4>
              <table className="vars">
                <tbody>
                  {globals.map(([k, v]) => (
                    <tr key={k}><td>{k}</td><td className="type">{v.type}</td><Value v={v} /></tr>
                  ))}
                </tbody>
              </table>
            </>
          )}
          <h4>Kimenet eddig</h4>
          <div className="stdout-box">{trace.stdout.slice(0, view.stdout_len)}</div>
        </div>
      </div>
      {arrows && <Memory picture={picture} />}
      {drawn && <Flow source={code} marks={marks} current={view.line} />}
      <div className="scrub">
        <button className="btn quiet" onClick={() => go(0)} aria-label="Első lépés" disabled={at === 0}><IconFirst /></button>
        <button className="btn quiet" onClick={() => go(at - 1)} aria-label="Előző lépés" disabled={at === 0}><IconBack /></button>
        <input type="range" min={0} max={n - 1} value={at} onChange={(e) => go(Number(e.target.value))} aria-label="Lépés" />
        <button className="btn" onClick={() => go(at + 1)} aria-label="Következő lépés" disabled={at >= n - 1}><IconStep /> Lépés</button>
        <button className="btn quiet" onClick={() => go(n - 1)} aria-label="Utolsó lépés" disabled={at >= n - 1}><IconLast /></button>
        {!!trace.memory?.length && <button className="btn quiet" aria-pressed={arrows} onClick={() => setArrows(!arrows)}>Memória</button>}
        {drawable(code) && <button className="btn quiet" aria-pressed={drawn} onClick={() => setDrawn(!drawn)}>Folyamatábra</button>}
        <span className="pos">{at + 1} / {n}{trace.truncated ? ", az eleje" : ""}</span>
      </div>
      {at === n - 1 && trace.truncated && <p className="small muted" style={{ padding: "0 0.8rem" }}>A léptetés itt véget ér, a program viszont még nem: ennyi lépést rögzítünk belőle. A folytatást és a teljes kimenetet a Futtatás gombbal látod.</p>}
      {at === n - 1 && trace.explanation && <div style={{ padding: "0 0.8rem 0.8rem" }}><ErrorExplanation e={trace.explanation} /></div>}
    </div>
  );
}
