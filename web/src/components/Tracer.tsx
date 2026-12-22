import { useCallback, useEffect, useMemo, useState } from "react";
import { CodeLines } from "../highlight";
import { IconBack, IconFirst, IconLast, IconStep } from "../icons";
import type { TraceResult, TraceValue } from "../types";
import { ErrorExplanation } from "./Output";

const EVENT_TEXT: Record<string, string> = {
  line: "Ezt a sort hajtja végre a Python.",
  return: "A függvény visszatér.",
  exception: "Kivétel keletkezett.",
};

const KIND: Record<string, string> = { list: "lista", dict: "szótár", set: "halmaz" };
const FRAME: Record<string, string> = { "<modul>": "főprogram", "<lambda>": "lambda", "<genexpr>": "generátorkifejezés" };

function Value({ v }: { v: TraceValue }) {
  return (
    <td>
      {v.repr}
      {v.same && <div className="same">ugyanaz a {KIND[v.type] ?? "objektum"}: {v.same.join(", ")}</div>}
    </td>
  );
}

/** Plays back a recorded run. Stepping back is replaying the recording, nothing is re-run. */
export function Tracer({ code, trace }: { code: string; trace: TraceResult }) {
  const [i, setI] = useState(0);
  const n = trace.steps.length;
  const step = trace.steps[Math.min(i, n - 1)];
  const prev = i > 0 ? trace.steps[i - 1] : undefined;
  const go = useCallback((to: number) => setI(Math.max(0, Math.min(n - 1, to))), [n]);
  useEffect(() => setI(0), [trace]);

  const changed = useMemo(() => {
    const out = new Set<string>();
    if (!step) return out;
    for (const [k, v] of Object.entries(step.locals)) {
      const before = prev && prev.function === step.function ? prev.locals[k] : undefined;
      if (!before || before.repr !== v.repr) out.add(k);
    }
    return out;
  }, [step, prev]);

  const onKey = (e: React.KeyboardEvent) => {
    if (e.key === "ArrowRight") (go(i + 1), e.preventDefault());
    if (e.key === "ArrowLeft") (go(i - 1), e.preventDefault());
    if (e.key === "Home") (go(0), e.preventDefault());
    if (e.key === "End") (go(n - 1), e.preventDefault());
  };

  if (n === 0)
    return (
      <div className="output">
        {trace.error && <div className="verdict bad">A program el sem indult: {trace.error.type}: {trace.error.message}</div>}
        {trace.explanation && <ErrorExplanation e={trace.explanation} />}
      </div>
    );

  const vars = Object.entries(step.locals);
  const globals = Object.entries(step.globals ?? {});
  return (
    <div onKeyDown={onKey}>
      <div className="tracer">
        <CodeLines code={code} current={step.line} errLine={step.event === "exception" ? step.line : null} />
        <div className="state" aria-live="polite">
          <div className={`event-note ${step.event === "exception" ? "exc" : ""}`}>
            <b>{step.line}. sor</b> · {EVENT_TEXT[step.event]}
            {step.event === "return" && step.value && <> Visszaadott érték: <code>{step.value.repr}</code></>}
            {step.exception && <> <code>{step.exception}</code></>}
          </div>
          <h4>Hívási verem</h4>
          <div className="stack">{step.stack.map((f, k) => <span key={k}>{FRAME[f] ?? f}</span>)}</div>
          <h4>{step.function === "<modul>" ? "Változók" : `Helyi változók: ${FRAME[step.function] ?? step.function}`}</h4>
          {vars.length === 0 ? (
            <p className="small muted">Még nincs változó.</p>
          ) : (
            <table className="vars">
              <tbody>
                {vars.map(([k, v]) => (
                  <tr key={`${i}-${k}`} className={changed.has(k) ? "changed" : ""}>
                    <td>{k}</td>
                    <td className="type">{v.type}</td>
                    <Value v={v} />
                  </tr>
                ))}
              </tbody>
            </table>
          )}
          {globals.length > 0 && (
            <>
              <h4>A modul változói</h4>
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
          <div className="stdout-box">{trace.stdout.slice(0, step.stdout_len)}</div>
        </div>
      </div>
      <div className="scrub">
        <button className="btn quiet" onClick={() => go(0)} aria-label="Első lépés" disabled={i === 0}><IconFirst /></button>
        <button className="btn quiet" onClick={() => go(i - 1)} aria-label="Előző lépés" disabled={i === 0}><IconBack /></button>
        <input type="range" min={0} max={n - 1} value={i} onChange={(e) => go(Number(e.target.value))} aria-label="Lépés" />
        <button className="btn" onClick={() => go(i + 1)} aria-label="Következő lépés" disabled={i >= n - 1}><IconStep /> Lépés</button>
        <button className="btn quiet" onClick={() => go(n - 1)} aria-label="Utolsó lépés" disabled={i >= n - 1}><IconLast /></button>
        <span className="pos">{i + 1} / {n}{trace.truncated ? " (levágva)" : ""}</span>
      </div>
      {i === n - 1 && trace.explanation && <div style={{ padding: "0 0.8rem 0.8rem" }}><ErrorExplanation e={trace.explanation} /></div>}
    </div>
  );
}
