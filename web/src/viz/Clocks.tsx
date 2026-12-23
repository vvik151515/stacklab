import { useState } from "react";
import { lasting, met, offsetText, type Met, type Shown } from "../clockmodel";
import type { VizProps } from "./Viz";
import { VizHead } from "./Viz";
import { useViz } from "./useViz";

interface Place { name: string; zone: string }
interface Day { label: string; start: string }
interface Goal { text: string; met: Met }
interface Result { source: { kind: string; label: string }; every: number; frames: Shown[][] }

/** One slider moves one moment, and every place shows it on its own clock. The learner can measure from a chosen moment. */
export function Clocks({ data }: VizProps) {
  const places = data.places as Place[];
  const days = data.days as Day[];
  const goals = data.goals as Goal[];
  const every = Number(data.every ?? 30);
  const count = Number(data.count ?? 25);
  const [day, setDay] = useState(0);
  const [at, setAt] = useState(0);
  const [mark, setMark] = useState(0);
  const [reached, setReached] = useState<Met[]>([]);
  const { data: r, error } = useViz<Result>("clocks", { start: days[day].start, every, count, zones: places.map((p) => p.zone) });
  const now = r?.frames[at];
  const go = (to: number) => {
    if (!r) return;
    setAt(to);
    setReached([...new Set([...reached, ...met(r.frames, every, to, mark)])]);
  };
  const pick = (d: number) => { setDay(d); setAt(0); setMark(0); };
  const passed = (at - mark) * every;
  const wall = r && now ? now[0].wall - r.frames[mark][0].wall : 0;
  return (
    <>
      <VizHead title={String(data.title ?? "Egy pillanat, több óra")} source={r?.source} />
      <div className="viz-canvas ck">
        {error && <p className="error-box">{error}</p>}
        <div className="ck-places" aria-live="polite">
          {now && places.map((p, k) => (
            <div key={p.zone} className={now[k].again ? "again" : ""}>
              <b>{p.name}</b>
              <span className="ck-time">{now[k].time}</span>
              <span>{now[k].date}, {now[k].day}</span>
              <code>{offsetText(now[k].offset)}</code>
              {now[k].again && <small>másodszor ezen az éjszakán</small>}
            </div>
          ))}
        </div>
        <div className="ck-measure">
          {now && <p>Egy ottani napló sora ({places[0].name}): <code>{now[0].text}</code></p>}
          <p>A jelölő óta eltelt: <b>{lasting(passed)}</b>. A falióra szerint ({places[0].name}): <b className={wall === passed ? "" : "bad"}>{lasting(wall)}</b>.</p>
        </div>
      </div>
      <div className="viz-controls ck-controls">
        <div className="btn-row">
          {days.map((d, k) => <button key={d.start} className="btn" aria-pressed={k === day} onClick={() => pick(k)}>{d.label}</button>)}
        </div>
        <label>A pillanat
          <input type="range" min={0} max={count - 1} value={at} aria-valuetext={now ? `${places[0].name}: ${now[0].time}` : undefined} onChange={(e) => go(Number(e.target.value))} />
        </label>
        <div className="btn-row">
          <button className="btn quiet" disabled={at === 0} onClick={() => go(at - 1)}>Vissza {every} perccel</button>
          <button className="btn quiet" disabled={at === count - 1} onClick={() => go(at + 1)}>Előre {every} perccel</button>
          <button className="btn quiet" disabled={mark === at} onClick={() => setMark(at)}>Innen mérem az időt</button>
        </div>
        <ul className="fc-goals">
          {goals.map((g) => <li key={g.met} className={reached.includes(g.met) ? "done" : ""}>{reached.includes(g.met) ? "✓" : "○"} {g.text}</li>)}
        </ul>
      </div>
    </>
  );
}
