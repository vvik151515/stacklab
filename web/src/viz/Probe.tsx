import { useState } from "react";
import { article } from "../labels";
import type { VizProps } from "./Viz";
import { VizHead } from "./Viz";

/** One step of a calculation: what it should do, its code, what it gave, and (from the fault on) what it should have given. */
interface Step { does: string; code: string; value: string; want?: string }
interface Item { title: string; input: string; want: string; steps: Step[]; fixed: string; why: string }

/** The learner looks between the steps of a wrong calculation and says of each value whether it is still good. */
export function Probe({ data }: VizProps) {
  const items = data.items as Item[];
  const [at, setAt] = useState(0);
  const [asked, setAsked] = useState<number[]>([]); // the steps judged right, in order
  const [open, setOpen] = useState<number | null>(null);
  const [missed, setMissed] = useState(false);
  const { title, input, want, steps, fixed, why } = items[at];
  const fault = steps.findIndex((s) => s.want !== undefined);
  // The input is known to be good and the result to be bad; every answer moves one of the two ends.
  const good = Math.max(-1, ...asked.filter((i) => i < fault));
  const bad = Math.min(steps.length - 1, ...asked.filter((i) => i >= fault));
  const found = bad - good === 1;
  const fewest = Math.ceil(Math.log2(steps.length));
  const go = (i: number) => { setAt(i); setAsked([]); setOpen(null); setMissed(false); };
  const judge = (ok: boolean) => {
    if (open === null) return;
    if (ok !== open < fault) { setMissed(true); return; }
    setAsked([...asked, open]);
    setOpen(null);
    setMissed(false);
  };

  return (
    <>
      <VizHead title={String(data.title ?? "Melyik lépés rontotta el?")} />
      <div className="viz-canvas pr">
        <p className="nl-text">{title}</p>
        <p>Bemenet: <code>{input}</code></p>
        <ol>
          {steps.map((s, i) => {
            const state = found && i === fault ? "fault" : i <= good ? "good" : i >= bad ? "bad" : "";
            const last = i === steps.length - 1;
            const shown = asked.includes(i) || open === i || last || found;
            return (
              <li key={i} className={state}>
                <div className="pr-does">{s.does}</div>
                {shown ? <code>{s.value}</code> : state ? <small>{state === "good" ? "nem kell megnézni: a későbbi lépés után is jó volt" : "nem kell megnézni: már előbb is rossz volt"}</small>
                  : <button className="btn" disabled={open !== null} onClick={() => setOpen(i)}>Mi van utána?</button>}
                {open === i && (
                  <div className="pr-judge">
                    <span>Jó ez {article(i + 1)} {i + 1}. lépés után?</span>
                    <button className="btn" onClick={() => judge(true)}>Még jó</button>
                    <button className="btn" onClick={() => judge(false)}>Már rossz</button>
                    {missed && <p className="cl-wrong">Nem így van. Számold ki kézzel a bemenetből, minek kellene itt állnia, és vesd össze jelről jelre.</p>}
                  </div>
                )}
              </li>
            );
          })}
        </ol>
        <p>A leírás szerint ez kellene: <code>{want}</code></p>
        <div className="nl-answer" aria-live="polite">
          {found && (
            <>
              <span className="verdict ok">✓ {article(fault + 1) === "az" ? "Az" : "A"} {fault + 1}. lépés a hibás, {asked.length} kérdésből.</span>
              {asked.length > fewest && <> Felezéssel {fewest} is elég: mindig a megmaradt szakasz közepén kérdezz.</>}
              <p>{why}</p>
              <dl>
                <dt>Kellett volna</dt><dd><code>{steps[fault].want}</code></dd>
                <dt>A hibás kód</dt><dd><code>{steps[fault].code}</code></dd>
                <dt>Javítva</dt><dd><code>{fixed}</code></dd>
              </dl>
            </>
          )}
        </div>
      </div>
      <div className="viz-controls">
        <div className="btn-row">
          <button className="btn quiet" disabled={!asked.length && open === null} onClick={() => go(at)}>Elölről</button>
          <button className="btn quiet" disabled={at === 0} onClick={() => go(at - 1)}>Előző eset</button>
          <button className="btn quiet" disabled={at === items.length - 1} onClick={() => go(at + 1)}>Következő eset</button>
          <span className="nl-count">{at + 1}. eset, összesen {items.length}; eddig {asked.length} kérdés</span>
        </div>
      </div>
    </>
  );
}
