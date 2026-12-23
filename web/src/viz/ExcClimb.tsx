import { useState } from "react";
import { type Fault, type Goal, type Handler, reached, run, type Setting } from "../excmodel";
import type { VizProps } from "./Viz";
import { VizHead } from "./Viz";

const FAULTS: [Fault, string][] = [["none", "Minden rendben"], ["file", "Hiányzik a fájl"], ["value", "Rossz sor a fájlban"], ["typo", "Elírás a programban"]];
const PLACES: [keyof Setting, string][] = [["inner", "Az átalakításnál"], ["loop", "A ciklusban, soronként"], ["main", "A főprogramban"]];
const HANDLERS: [Handler, string][] = [["", "nincs try"], ["ValueError", "except ValueError"], ["OSError", "except OSError"], ["Exception", "except Exception"]];
const MARK = { raised: "itt keletkezett", passed: "továbbment", caught: "itt állt meg", ran: "", skipped: "" };

/** The learner sets what goes wrong and who catches it; the figure shows how far the exception gets. */
export function ExcClimb({ data }: VizProps) {
  const goals = data.goals as { text: string; met: Goal }[];
  const [fault, setFault] = useState<Fault>("value");
  const [s, setS] = useState<Setting>({ inner: "", loop: "", main: "" });
  const [met, setMet] = useState<Goal[]>([]);
  const change = (f: Fault, next: Setting) => {
    setFault(f);
    setS(next);
    setMet([...new Set([...met, ...goals.map((g) => g.met).filter((g) => reached(g, f, next))])]);
  };
  const now = run(fault, s);
  return (
    <>
      <VizHead title={String(data.title ?? "Meddig jut a hiba?")} />
      <div className="viz-canvas ec">
        <ol className="ec-code">
          {now.lines.map((l, i) => (
            <li key={i} className={l.state}>
              <code>{l.text || " "}</code>
              {MARK[l.state] && <small>{MARK[l.state]}</small>}
              {l.state === "skipped" && l.text && <small className="sr-only">nem futott le</small>}
            </li>
          ))}
        </ol>
        <div className="ec-side" aria-live="polite">
          <div>
            <b>A képernyőn</b>
            <pre>{now.output.join("\n")}{now.error && <span className="bad">{now.output.length ? "\n" : ""}{now.error}: …</span>}</pre>
          </div>
          <div>
            <b>A kivétel útja</b>
            {now.climb.length ? <ol>{now.climb.map((c, i) => <li key={i} className={c.what}>{c.place === "a főprogram" ? c.place : <code>{c.place}</code>}: {MARK[c.what]}</li>)}</ol> : <p>Nem keletkezett kivétel.</p>}
          </div>
          <small>A halvány sorok nem futottak le.</small>
        </div>
      </div>
      <div className="viz-controls ec-controls">
        <div className="btn-row">{FAULTS.map(([f, label]) => <button key={f} className="btn" aria-pressed={f === fault} onClick={() => change(f, s)}>{label}</button>)}</div>
        <div className="ec-places">
          {PLACES.map(([key, label]) => (
            <label key={key}>{label}
              <select value={s[key]} onChange={(e) => change(fault, { ...s, [key]: e.target.value as Handler })}>{HANDLERS.map(([h, text]) => <option key={h} value={h}>{text}</option>)}</select>
            </label>
          ))}
        </div>
        <ul className="fc-goals">{goals.map((g) => <li key={g.met} className={met.includes(g.met) ? "done" : ""}>{met.includes(g.met) ? "✓" : "○"} {g.text}</li>)}</ul>
      </div>
    </>
  );
}
