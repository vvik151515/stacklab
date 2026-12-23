import { useEffect, useMemo, useRef, useState } from "react";
import { api } from "../api";
import { CodeLines } from "../highlight";
import { type Knob, knobsOf, valueIn, withValue } from "../knobs";
import { lineMarks } from "../labels";
import type { TraceResult } from "../types";

/** Change a value and see at once what runs, what is passed over and what comes out. The saved code stays as it was. */
export function Lab({ code, vary, stdin, onCode }: { code: string; vary: string; stdin: string; onCode: (code: string | null) => void }) {
  const knobs = useMemo(() => knobsOf(vary), [vary]);
  const [live, setLive] = useState<string | null>(null);
  const [trace, setTrace] = useState<TraceResult | null>(null);
  const asked = useRef(0);
  const shown = live ?? code;

  useEffect(() => {
    if (live === null) return;
    const mine = ++asked.current;
    const t = window.setTimeout(async () => {
      const r = await api.trace(live, stdin);
      if (asked.current === mine) setTrace(r); // a slower, older answer must not overwrite a newer one
    }, 120);
    return () => window.clearTimeout(t);
  }, [live, stdin]);

  const set = (k: Knob, value: string) => {
    const next = withValue(shown, k, value);
    setLive(next);
    onCode(next);
  };
  const stop = () => { asked.current++; setLive(null); setTrace(null); onCode(null); };

  return (
    <div className="lab">
      <div className="lab-knobs">
        <b>Próbáld más értékkel</b>
        {knobs.map((k) => {
          const value = valueIn(shown, k.name);
          return (
            <label key={k.name}>
              <code>{k.name}</code>
              {k.options ? (
                <select value={value} onChange={(e) => set(k, e.target.value)}>{k.options.map((o) => <option key={o} value={o}>{o === "" ? "(üres)" : o}</option>)}</select>
              ) : (
                <>
                  <input type="range" min={k.min} max={k.max} step={k.step} value={value} onChange={(e) => set(k, e.target.value)} />
                  <output>{value}</output>
                </>
              )}
            </label>
          );
        })}
        {live !== null && <button className="btn quiet small" onClick={stop}>Eredeti értékek</button>}
      </div>
      {live !== null && (
        <>
          <CodeLines code={live} marks={trace ? lineMarks(trace.views, trace.views.length) : undefined} errLine={trace?.error?.line} />
          <div className="output" aria-live="polite">
            <div className="small muted">Kimenet ezekkel az értékekkel</div>
            <pre>{trace ? trace.stdout || (trace.error ? "" : "(a program nem írt ki semmit)") : "…"}</pre>
            {trace?.error && <div className="verdict bad">{trace.error.type}: {trace.error.message}</div>}
          </div>
        </>
      )}
    </div>
  );
}
