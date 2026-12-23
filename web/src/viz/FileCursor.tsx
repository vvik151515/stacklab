import { useState } from "react";
import { begin, type FileState, type Move, step } from "../filemodel";
import type { VizProps } from "./Viz";
import { VizHead } from "./Viz";

interface Goal { text: string; met: "nothing" | "emptied" | "added" | "waiting" }

/** One character after the other, with the place where the reading stands. */
function Strip({ text, at }: { text: string; at?: number }) {
  if (text === "") return <span className="fc-none">(üres)</span>;
  return (
    <span className="fc-strip">
      {[...text].map((c, k) => (
        <span key={k} className={`${at !== undefined && k < at ? "read" : ""} ${k === at ? "next" : ""}`}>{c === "\n" ? <><i title="sorvége jel">↵</i><br /></> : c === " " ? "\u00a0" : c}</span>
      ))}
      {at === text.length && <span className="next end" />}
    </span>
  );
}

/** The learner gives the commands; the figure shows what they do to the reading place, the memory and the disk. */
export function FileCursor({ data }: VizProps) {
  const name = String(data.name);
  const add = String(data.write);
  const goals = data.goals as Goal[];
  const [s, setS] = useState<FileState>(() => begin(String(data.text)));
  const [met, setMet] = useState<string[]>([]);
  const go = (move: Move) => {
    const next = step(s, move, name, add);
    setS(next);
    setMet([...new Set([...met, ...next.met])]);
  };
  const button = (move: Move, label: string) => <button className="btn" onClick={() => go(move)}><code>{label}</code></button>;
  const last = s.log.slice(-6);
  return (
    <>
      <VizHead title={String(data.title ?? "Hol tart a fájl?")} />
      <div className="viz-canvas fc">
        <div className="fc-places">
          <div>
            <b>A lemezen: {name}</b>
            <Strip text={s.disk} at={s.mode === "r" ? s.at : undefined} />
            <small>{s.mode === "r" ? "A jelölő mutatja, honnan folytatódik az olvasás." : "Ezt látná most egy másik program."}</small>
          </div>
          <div className={s.waiting ? "" : "idle"}>
            <b>A program memóriájában, kiírásra vár</b>
            <Strip text={s.waiting} />
            <small>{s.waiting ? "Ha most elmegy az áram, ez elveszik." : "Most nincs kiírásra váró szöveg."}</small>
          </div>
        </div>
        <ol className="fc-log" aria-live="polite" start={s.log.length - last.length + 1}>
          {last.map((l, k) => <li key={s.log.length - last.length + k} className={l.error ? "bad" : ""}><code>{l.code}</code>{l.answer && <span>{l.error ? "" : "értéke: "}<code>{l.answer}</code></span>}</li>)}
          {!last.length && <li className="fc-none">Még nem adtál ki parancsot.</li>}
        </ol>
      </div>
      <div className="viz-controls fc-controls">
        <div className="btn-row">{button("open r", `open("${name}")`)}{button("open w", `open("${name}", "w")`)}{button("open a", `open("${name}", "a")`)}</div>
        <div className="btn-row">
          {button("readline", "f.readline()")}{button("read", "f.read()")}{button("write", `f.write("${add.replaceAll("\n", "\\n")}")`)}{button("close", "f.close()")}
          <button className="btn quiet" onClick={() => setS(begin(String(data.text)))}>Elölről</button>
        </div>
        <ul className="fc-goals">{goals.map((g) => <li key={g.met} className={met.includes(g.met) ? "done" : ""}>{met.includes(g.met) ? "✓" : "○"} {g.text}</li>)}</ul>
      </div>
    </>
  );
}
