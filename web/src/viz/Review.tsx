import { useState } from "react";
import type { VizProps } from "./Viz";
import { VizHead } from "./Viz";

/** One sentence of the request: the lines that belong to it, whether they do what it asks, and a call that shows it. */
interface Need { text: string; lines: number[]; holds: boolean; call: string; got: string; want: string; why: string }
interface Item { request: string; code: string[]; needs: Need[] }
interface Said { line: number | null; holds?: boolean }

/** Reading a received function against its request: which line keeps which promise, and which promise has no line. */
export function Review({ data }: VizProps) {
  const items = data.items as Item[];
  const [at, setAt] = useState(0);
  const [need, setNeed] = useState(0);
  const [said, setSaid] = useState<Record<number, Said>>({}); // the answers found right
  const [wrong, setWrong] = useState("");
  const { request, code, needs } = items[at];
  const n = needs[need];
  const now = said[need];
  const done = (i: number) => said[i] !== undefined && (said[i].line === null || said[i].holds !== undefined);
  const all = needs.every((_, i) => done(i));
  const go = (i: number) => { setAt(i); setNeed(0); setSaid({}); setWrong(""); };
  const pick = (i: number) => { setNeed(i); setWrong(""); };
  const choose = (line: number | null) => {
    if (now) return;
    const right = line === null ? n.lines.length === 0 : n.lines.includes(line);
    if (right) { setSaid({ ...said, [need]: { line } }); setWrong(""); }
    else if (line === null) setWrong("Van hozzá sor. Keresd meg azt, amelyik erről a mondatról dönt.");
    else setWrong(n.lines.length ? `A ${line}. sor nem erről a mondatról szól.`.replace(/^A (1|5)\./, "Az $1.") : `Mit tesz a ${line}. sor? Nem ezt a mondatot teljesíti.`.replace(/a (1|5)\. sor/, "az $1. sor"));
  };
  const judge = (holds: boolean) => {
    if (holds === n.holds) { setSaid({ ...said, [need]: { ...now, holds } }); setWrong(""); }
    else setWrong(n.holds ? "Próbálj ki rajta egy konkrét értéket: a határon is azt adja, amit a mondat kér." : "Próbálj ki rajta egy konkrét értéket a határon. Biztosan azt adja, amit a mondat kér?");
  };
  const verdict = (i: number) => (!done(i) ? "" : needs[i].holds ? "teljesül" : needs[i].lines.length ? "a sor mást tesz" : "nincs hozzá sor");
  const good = needs.filter((x) => x.holds).length;

  return (
    <>
      <VizHead title={String(data.title ?? "Melyik mondathoz melyik sor tartozik?")} />
      <div className="viz-canvas rv">
        <p className="nl-text">{request}</p>
        <div className="rv-two">
          <ol className="rv-needs" aria-label="A kérés mondatai">
            {needs.map((x, i) => (
              <li key={i}>
                <button aria-pressed={i === need} className={done(i) ? (x.holds ? "right" : "wrong") : ""} onClick={() => pick(i)}>
                  <span>{x.text}</span>{done(i) && <small>{verdict(i)}</small>}
                </button>
              </li>
            ))}
          </ol>
          <div>
            <div className="rv-code" role="group" aria-label="A kapott kód sorai">
              {code.map((line, i) => (
                <button key={i} aria-pressed={now?.line === i + 1} disabled={!!now} onClick={() => choose(i + 1)}><small>{i + 1}</small><code>{line}</code></button>
              ))}
            </div>
            <button className="btn" disabled={!!now} onClick={() => choose(null)}>Nincs hozzá sor</button>
          </div>
        </div>
        <div className="nl-answer" aria-live="polite">
          {wrong && <p className="cl-wrong">{wrong}</p>}
          {!now && !wrong && <span className="muted">Kattints arra a sorra, amely a kijelölt mondatról dönt, vagy mondd meg, hogy nincs ilyen.</span>}
          {now && !done(need) && (
            <div className="pr-judge">
              <span>Pontosan azt teszi ez a sor, amit a mondat kér?</span>
              <button className="btn" onClick={() => judge(true)}>Igen</button>
              <button className="btn" onClick={() => judge(false)}>Mást tesz</button>
            </div>
          )}
          {done(need) && (
            <>
              <p>{n.why}</p>
              <p><code>{n.call}</code> eredménye <code>{n.got}</code>{n.holds ? ", ahogy a kérés mondja." : <>, a kérés szerint <code>{n.want}</code> kellene.</>}</p>
            </>
          )}
          {all && <p><b>{needs.length} mondatból {good} teljesül.</b> Te mit döntenél: elfogadod, javítod vagy elveted?</p>}
        </div>
      </div>
      <div className="viz-controls">
        <div className="btn-row">
          <button className="btn" disabled={!done(need) || all} onClick={() => pick(needs.findIndex((_, i) => !done(i)))}>Következő mondat</button>
          <button className="btn quiet" onClick={() => go(at)}>Elölről</button>
          <button className="btn quiet" disabled={at === 0} onClick={() => go(at - 1)}>Előző kérés</button>
          <button className="btn quiet" disabled={at === items.length - 1} onClick={() => go(at + 1)}>Másik kérés</button>
        </div>
      </div>
    </>
  );
}
