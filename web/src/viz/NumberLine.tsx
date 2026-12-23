import { useState } from "react";
import type { VizProps } from "./Viz";
import { VizHead } from "./Viz";
import { useViz } from "./useViz";

interface Item { text: string; test: string; why?: string }
interface Result { source: { kind: string; label: string }; fits: number[] }

/** A sentence with a limit in it: the learner marks the numbers it allows, then sees the condition and the edge. */
export function NumberLine({ data }: VizProps) {
  const items = data.items as Item[];
  const first = Number(data.first ?? 1);
  const last = Number(data.last ?? 10);
  const [at, setAt] = useState(0);
  const [marked, setMarked] = useState<number[]>([]);
  const [shown, setShown] = useState(false);
  const [good, setGood] = useState<number[]>([]);
  const item = items[at];
  const { data: r } = useViz<Result>("numberline", { test: item.test, first, last });
  const numbers = Array.from({ length: last - first + 1 }, (_, i) => first + i);
  const wrong = r ? numbers.filter((n) => r.fits.includes(n) !== marked.includes(n)) : [];
  const go = (i: number) => { setAt(i); setMarked([]); setShown(false); };
  const toggle = (n: number) => { setMarked(marked.includes(n) ? marked.filter((m) => m !== n) : [...marked, n]); setShown(false); };
  const check = () => { setShown(true); if (!wrong.length && !good.includes(at)) setGood([...good, at]); };

  return (
    <>
      <VizHead title={String(data.title ?? "Melyik szám fér bele?")} source={r?.source} />
      <div className="viz-canvas">
        <p className="nl-text">{item.text}</p>
        <div className="nl-line" role="group" aria-label="Jelöld be a jó számokat">
          {numbers.map((n) => (
            <button key={n} aria-pressed={marked.includes(n)} className={shown ? (wrong.includes(n) ? "wrong" : "") : ""} onClick={() => toggle(n)}>{n}</button>
          ))}
        </div>
        <div className="nl-answer" aria-live="polite">
          {!shown ? <span className="muted">Kattints minden számra, amelyet a mondat megenged.</span>
            : wrong.length ? <span className="verdict bad">✗ Nem egyezik. Nézd meg újra: {wrong.join(", ")}.</span>
            : <><span className="verdict ok">✓ Pontosan ezek.</span> <code>{item.test}</code>{item.why && <p>{item.why}</p>}</>}
        </div>
      </div>
      <div className="viz-controls">
        <div className="btn-row">
          <button className="btn" disabled={!r} onClick={check}>Ellenőrzés</button>
          <button className="btn quiet" disabled={at === 0} onClick={() => go(at - 1)}>Előző mondat</button>
          <button className="btn quiet" disabled={at === items.length - 1} onClick={() => go(at + 1)}>Következő mondat</button>
          <span className="nl-count">{at + 1}. mondat, összesen {items.length}; kész: {good.length}</span>
        </div>
      </div>
    </>
  );
}
