import { useState } from "react";
import { type Goal, inside, type Json, met, read, segments, type Step, walk, written } from "../pathmodel";
import type { VizProps } from "./Viz";
import { VizHead } from "./Viz";

/** The learner picks a value in the text or types the way to it; each step shows what one holds there. */
export function JsonPath({ data }: VizProps) {
  const name = String(data.name ?? "adat");
  const value = data.value as Json;
  const goals = data.goals as { text: string; met: Goal }[];
  const [typed, setTyped] = useState(String(data.start ?? name));
  const [reached, setReached] = useState<Goal[]>([]);
  const steps = read(typed, name);
  const now = steps && walk(value, steps, name);
  const go = (text: string) => {
    setTyped(text);
    const to = read(text, name);
    if (to) setReached([...new Set([...reached, ...met(walk(value, to, name))])]);
  };
  const lit = (at: Step[]) => Boolean(now && !now.error && steps && inside(at, steps));
  return (
    <>
      <VizHead title={String(data.title ?? "Merre van az érték?")} />
      <div className="viz-canvas jp">
        <pre className="jp-text">
          {segments(value).map((s, k) => s.pick
            ? <button key={k} type="button" className={lit(s.at) ? "lit" : ""} aria-label={`${s.text}, útja: ${written(s.at, name)}`} onClick={() => go(written(s.at, name))}>{s.text}</button>
            : <span key={k} className={lit(s.at) ? "lit" : ""}>{s.text}</span>)}
        </pre>
        <label className="jp-path">Az út
          <input value={typed} spellCheck={false} autoCapitalize="off" autoComplete="off" onChange={(e) => go(e.target.value)} />
        </label>
        <div aria-live="polite">
          {now ? (
            <ol className="jp-steps">
              {now.places.map((p, k) => (
                <li key={k} className={now.error && k === now.places.length - 1 ? "bad" : ""}>
                  <code>{p.step}</code>
                  <span>{p.kind ? <><b>{p.kind}</b>: {p.detail}</> : <><b>Itt áll meg a program.</b> {p.detail}</>}</span>
                </li>
              ))}
            </ol>
          ) : <p className="jp-wait">Ez még nem teljes út. Minden lépés szögletes zárójelben áll: a kulcs idézőjelek között, a sorszám anélkül.</p>}
        </div>
      </div>
      <div className="viz-controls ec-controls">
        <div className="btn-row">
          <button className="btn quiet" disabled={!steps?.length} onClick={() => steps && go(written(steps.slice(0, -1), name))}>Egy lépés vissza</button>
          <button className="btn quiet" disabled={typed === name} onClick={() => go(name)}>Elölről</button>
        </div>
        <ul className="fc-goals">{goals.map((g) => <li key={g.met} className={reached.includes(g.met) ? "done" : ""}>{reached.includes(g.met) ? "✓" : "○"} {g.text}</li>)}</ul>
      </div>
    </>
  );
}
