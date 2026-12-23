import { useState } from "react";
import type { VizProps } from "./Viz";
import { VizHead } from "./Viz";

interface Item { parts: [string, string?][]; why?: string }

/** A sentence cut into parts: the learner says what each part does; a wrong role is shown, not corrected. */
export function Parts({ data }: VizProps) {
  const roles = data.roles as string[];
  const items = data.items as Item[];
  const [at, setAt] = useState(0);
  const [given, setGiven] = useState<Record<number, string>>({});
  const [open, setOpen] = useState<number | null>(null);
  const [good, setGood] = useState<number[]>([]);
  const { parts, why } = items[at];
  const asked = parts.flatMap(([, role], i) => (role ? [i] : []));
  const current = open ?? asked.find((i) => given[i] !== parts[i][1]) ?? null;
  const done = asked.every((i) => given[i] === parts[i][1]);
  const go = (i: number) => { setAt(i); setGiven({}); setOpen(null); };
  const give = (role: string) => {
    if (current === null) return;
    const next = { ...given, [current]: role };
    setGiven(next);
    setOpen(parts[current][1] === role ? null : current);
    if (asked.every((i) => next[i] === parts[i][1]) && !good.includes(at)) setGood([...good, at]);
  };

  return (
    <>
      <VizHead title={String(data.title ?? "Szedd részekre a mondatot")} />
      <div className="viz-canvas">
        <div className="pt-line">
          {parts.map(([text, role], i) => role ? (
            <button key={i} aria-pressed={i === current && !done} className={given[i] ? (given[i] === role ? "right" : "wrong") : ""} onClick={() => setOpen(i)}>
              <span>{text}</span><small>{given[i] ?? "?"}</small>
            </button>
          ) : <span key={i} className="pt-plain">{text}</span>)}
        </div>
        <div className="pt-roles" role="group" aria-label="A kijelölt rész szerepe">
          {roles.map((role) => <button key={role} className="btn" disabled={done} onClick={() => give(role)}>{role}</button>)}
        </div>
        <div className="nl-answer" aria-live="polite">
          {done ? <><span className="verdict ok">✓ Minden rész a helyén.</span>{why && <p>{why}</p>}</>
            : current !== null && given[current] ? <span className="verdict bad">✗ „{parts[current][0]}”: nem ez a szerepe. Próbálj másikat.</span>
            : <span className="muted">Mi a kék keretes rész szerepe? Válassz a gombok közül, vagy kattints egy másik részre.</span>}
        </div>
      </div>
      <div className="viz-controls">
        <div className="btn-row">
          <button className="btn quiet" disabled={at === 0} onClick={() => go(at - 1)}>Előző</button>
          <button className="btn quiet" disabled={at === items.length - 1} onClick={() => go(at + 1)}>Következő</button>
          <span className="nl-count">{at + 1} / {items.length}, kész: {good.length}</span>
        </div>
      </div>
    </>
  );
}
