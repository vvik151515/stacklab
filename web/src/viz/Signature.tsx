import { useEffect, useState } from "react";
import type { VizProps } from "./Viz";
import { VizHead } from "./Viz";
import { useViz } from "./useViz";

interface Param { name: string; kind: string; default: string | null; got: string | null; many: boolean }
interface Result { source: { kind: string; label: string }; params: Param[]; problem: string | null; unclear: string | null }
interface Sample { header: string; call: string }
interface Goal { text: string; got?: Record<string, string | null>; says?: string }

const reached = (g: Goal, r: Result) =>
  !r.unclear && (g.says ? Boolean(r.problem?.includes(g.says)) : !r.problem)
  && Object.entries(g.got ?? {}).every(([name, value]) => r.params.find((p) => p.name === name)?.got === value);

/** A header and a call to type: every parameter shows what it got, by place, by name or from its default. */
export function Signature({ data, id }: VizProps) {
  const samples = (data.samples as Sample[]) ?? [{ header: String(data.header), call: String(data.call ?? "") }];
  const goals = (data.goals as Goal[]) ?? [];
  const [pick, setPick] = useState(0);
  const [call, setCall] = useState(samples[0].call);
  const [done, setDone] = useState<number[]>([]);
  const { header } = samples[pick];
  const { data: r } = useViz<Result>("signature", { header, call });
  const met = r ? goals.findIndex((g, i) => !done.includes(i) && reached(g, r)) : -1;
  useEffect(() => { if (met >= 0) setDone((d) => [...d, met]); }, [met]);

  return (
    <>
      <VizHead title={String(data.title ?? "Melyik érték hová kerül?")} source={r?.source} />
      <div className="viz-canvas">
        {samples.length > 1 && (
          <div className="seg sg-pick" role="group" aria-label="Függvény">
            {samples.map((s, k) => <button key={k} aria-pressed={pick === k} onClick={() => { setPick(k); setCall(s.call); }}>{s.header.split("(")[0]}</button>)}
          </div>
        )}
        <div className="sg-row"><span>A fejléc</span><code>{header}</code></div>
        <div className="sg-row">
          <label htmlFor={`${id}-hivas`}>A hívásod</label>
          <input id={`${id}-hivas`} value={call} maxLength={200} onChange={(e) => setCall(e.target.value)} spellCheck={false} autoComplete="off" autoCapitalize="none" />
        </div>
        <div className="sg-params" aria-live="polite">
          {r?.params.map((p) => (
            <div key={p.name} className={p.got !== null ? "got" : p.default !== null || p.many ? "rest" : "none"}>
              <b>{p.name}</b>
              <code>{p.got ?? p.default ?? (p.many ? "semmi" : "?")}</code>
              <span>{p.got !== null ? "a hívásból" : p.default !== null ? "az alapérték" : p.many ? "nem adtál ilyet" : "nem kapott értéket"}</span>
              <small>{p.kind}</small>
            </div>
          ))}
        </div>
        {r && (r.unclear ? <p className="sg-unclear">{r.unclear}</p> : <div className={`verdict ${r.problem ? "bad" : "ok"}`}>{r.problem ? `✗ TypeError. ${r.problem}` : "✓ Érvényes hívás."}</div>)}
      </div>
      {goals.length > 0 && <div className="viz-controls tm-foot"><ul className="tm-goals">{goals.map((g, i) => <li key={i} className={done.includes(i) ? "done" : ""}>{g.text}{done.includes(i) && <b> kész</b>}</li>)}</ul></div>}
    </>
  );
}
