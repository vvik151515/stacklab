import { useState } from "react";
import { article } from "../labels";
import type { VizProps } from "./Viz";
import { VizHead } from "./Viz";
import { useViz } from "./useViz";

interface Option { word: string; count: number; share: number; from: number[] }
interface Result {
  source: { kind: string; label: string };
  lines: string[];
  steps: { word: string; from: number[] }[];
  known: string[];
  options: Option[];
  done: boolean;
  same: number[];
  full: boolean;
}

const which = (from: number[]) => `${from.map((n) => `${n}.`).join(", ")} mondat`;

/** The learner plays the writing loop: picks a continuation, or lets the most frequent or the dice decide. */
export function NextWord({ data }: VizProps) {
  const [text, setText] = useState(((data.sentences as string[]) ?? []).join("\n"));
  const [path, setPath] = useState<string[]>([]);
  const [context, setContext] = useState(Number(data.context ?? 1));
  const { data: r } = useViz<Result>("nextword", { text, path, context });
  const title = String(data.title ?? "Te választod a következő szót");
  if (!r) return <VizHead title={title} />;

  const words = r.steps.map((s) => s.word);
  const add = (word: string) => setPath([...words, word]);
  const most = () => add(r.options.reduce((a, b) => (b.count > a.count ? b : a)).word);
  const draw = () => {
    let at = Math.random();
    const drawn = r.options.find((o) => {
      at -= o.share;
      return at < 0;
    });
    add((drawn ?? r.options[r.options.length - 1]).word);
  };
  const over = r.done || r.full;

  return (
    <>
      <VizHead title={title} source={r.source} />
      <div className="viz-canvas">
        <ol className="nw-lines">{r.lines.map((line, i) => <li key={i} className={r.same.includes(i + 1) && over ? "same" : ""}>{line}</li>)}</ol>
        <div className="nw-path" aria-live="polite">
          {r.steps.length === 0 && <span className="nw-start">A mondat még üres. Mivel kezdődjön?</span>}
          {r.steps.map((s, i) => (
            <span key={i} className={`nw-word${!over && i >= r.steps.length - context ? " seen" : ""}`}><b>{s.word}</b><small>{which(s.from)}</small></span>
          ))}
        </div>
        {!over && (
          <div className="nw-options">
            {r.options.map((o) => (
              <button key={o.word} onClick={() => add(o.word)}>
                <span className="nw-name">{o.word}</span>
                <span className="nw-bar"><span style={{ width: `${o.share * 100}%` }} /></span>
                <span className="nw-share">{Math.round(o.share * 100)}% ({o.count} eset, {which(o.from)})</span>
              </button>
            ))}
          </div>
        )}
        {over && (
          <div className={`verdict ${r.same.length ? "ok" : "bad"}`}>
            {r.full ? "Itt a hosszkorlát állította meg, nem a mondat vége."
              : r.same.length ? `Ez szó szerint ${article(r.same[0])} ${which(r.same)}.`
              : "Ilyen mondat nem volt. Nézd meg a szavak alatti sorszámokat: hol lép át egyik mondatból a másikba?"}
          </div>
        )}
      </div>
      <div className="viz-controls">
        <div className="btn-row">
          <button className="btn" disabled={over || !r.options.length} onClick={most}>A leggyakoribb</button>
          <button className="btn" disabled={over || !r.options.length} onClick={draw}>Sorsolás</button>
          <button className="btn quiet" disabled={!r.steps.length} onClick={() => setPath(words.slice(0, -1))}>Egy szót vissza</button>
          <button className="btn quiet" disabled={!r.steps.length} onClick={() => setPath([])}>Elölről</button>
        </div>
        {Boolean(data.choose) && (
          <div>
            <div>Hány szót néz vissza?</div>
            <div className="seg" role="group" aria-label="Hány szót néz vissza?">{[1, 2, 3].map((n) => <button key={n} aria-pressed={context === n} onClick={() => { setContext(n); setPath([]); }}>{n}</button>)}</div>
          </div>
        )}
        <details>
          <summary>Más mondatokat adok neki</summary>
          <textarea className="stdin" rows={7} maxLength={900} spellCheck={false} aria-label="Tanítómondatok, soronként egy" value={text} onChange={(e) => { setText(e.target.value); setPath([]); }} />
          <small>Soronként egy mondat, legfeljebb tizenkettő. Hasonló mondatokból lesz érdekes.</small>
        </details>
      </div>
    </>
  );
}
