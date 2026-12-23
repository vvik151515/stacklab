import { useState } from "react";
import type { VizProps } from "./Viz";
import { VizHead } from "./Viz";

/** Where a group starts, and what the program answers from there on. */
type Step = [number, string];
interface Broken { why: string; steps: Step[] }
interface Case { at: number; want: string }

const answer = (steps: Step[], at: number) => steps.filter(([from]) => from <= at).at(-1)?.[1] ?? "";

/** The learner picks values and the expected answers; hidden broken programs show how much the choice is worth. */
export function CaseLab({ data, id }: VizProps) {
  const rule = data.rule as Step[];
  const broken = data.broken as Broken[];
  const first = Number(data.first ?? 0);
  const last = Number(data.last ?? 100);
  const unit = String(data.unit ?? "");
  const answers = [...new Set(rule.map(([, a]) => a))];
  const [cases, setCases] = useState<Case[]>([]);
  const [at, setAt] = useState("");
  const [want, setWant] = useState(answers[0]);
  const [told, setTold] = useState(false); // the learner asked what is still missed
  const value = Number(at);
  const usable = at.trim() !== "" && Number.isInteger(value) && value >= first && value <= last;
  const wrong = cases.filter((c) => answer(rule, c.at) !== c.want);
  const catches = (b: Broken) => cases.filter((c) => answer(rule, c.at) === c.want && answer(b.steps, c.at) !== c.want);
  const caught = broken.filter((b) => catches(b).length > 0).length;
  const place = (n: number) => `${((n - first) / (last - first)) * 100}%`;

  const add = () => {
    if (!usable) return;
    setCases([...cases.filter((c) => c.at !== value), { at: value, want }].sort((a, b) => a.at - b.at));
    setAt("");
    setTold(false);
  };

  return (
    <>
      <VizHead title={String(data.title ?? "Mennyit fog meg a készleted?")} />
      <div className="viz-canvas cl">
        <form className="cl-add" onSubmit={(e) => { e.preventDefault(); add(); }}>
          <label htmlFor={`${id}-be`}>Próbaérték ({first}–{last}{unit && ` ${unit}`})</label>
          <input id={`${id}-be`} type="number" min={first} max={last} step={1} value={at} onChange={(e) => setAt(e.target.value)} />
          <label htmlFor={`${id}-var`}>a leírás szerint</label>
          <select id={`${id}-var`} value={want} onChange={(e) => setWant(e.target.value)}>{answers.map((a) => <option key={a}>{a}</option>)}</select>
          <button className="btn" disabled={!usable}>Felveszem</button>
        </form>
        <div className="cl-line" aria-hidden="true">
          {cases.map((c) => <i key={c.at} className={wrong.includes(c) ? "bad" : ""} style={{ left: place(c.at) }} />)}
          <span>{first}</span><span>{last}</span>
        </div>
        <ul className="cl-cases" aria-label="A felvett esetek">
          {cases.map((c) => (
            <li key={c.at} className={wrong.includes(c) ? "bad" : ""}>
              {c.at}: {c.want} <button aria-label={`${c.at} törlése`} onClick={() => setCases(cases.filter((o) => o !== c))}>×</button>
            </li>
          ))}
          {!cases.length && <li className="none">Még nincs eset.</li>}
        </ul>
        {wrong.length > 0 && <p className="cl-wrong">A {wrong.map((c) => c.at).join(", ")} várt értéke eltér a leírástól, ezért a <b>jó</b> programot is megbuktatná. Olvasd el újra a leírást.</p>}
        <ol className="cl-broken" aria-live="polite">
          {broken.map((b, i) => {
            const by = catches(b);
            return (
              <li key={i} className={by.length ? "caught" : ""}>
                <b>{i + 1}. hibás program</b>
                {by.length ? <span>megfogta: {by.map((c) => c.at).join(", ")}</span> : <span>átcsúszik</span>}
                {(by.length > 0 || told) && <small>{b.why}</small>}
              </li>
            );
          })}
        </ol>
      </div>
      <div className="viz-controls">
        <div className="btn-row">
          <button className="btn quiet" disabled={caught === broken.length || !cases.length || told} onClick={() => setTold(true)}>Mi a hiba a többiben?</button>
          <button className="btn quiet" disabled={!cases.length} onClick={() => { setCases([]); setTold(false); }}>Elölről</button>
          <span className="nl-count" aria-live="polite">{cases.length} eset, {caught} megfogva, összesen {broken.length} hibás program</span>
        </div>
      </div>
    </>
  );
}
