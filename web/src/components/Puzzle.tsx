import { useEffect, useState } from "react";
import { api } from "../api";
import { useChapter } from "../chapter";
import { CodeLines, highlightLine } from "../highlight";
import { IconCheck } from "../icons";
import { deepen, moved, nextDepth, type Placed } from "../pieces";
import type { CheckResult, PuzzleData } from "../types";
import { CheckList } from "./Exercise";

const Code = ({ text }: { text: string }) => <code>{text.split("\n").map((l, i) => <span key={i}>{highlightLine(l, true)}{"\n"}</span>)}</code>;

/** The sample solution in mixed pieces: the last help before the whole of it (ADR 0033). */
export function Puzzle({ id, data }: { id: string; data?: string }) {
  const { chapter } = useChapter();
  const [p, setP] = useState<PuzzleData | null>(null);
  const [placed, setPlaced] = useState<Placed[]>([]);
  const [at, setAt] = useState<number | null>(null);
  const [answer, setAnswer] = useState<{ result: CheckResult; right: number } | null>(null);
  const [told, setTold] = useState(false);
  const [busy, setBusy] = useState(false);
  useEffect(() => { api.puzzle(chapter.id, id).then(setP).catch(() => undefined); }, [chapter.id, id]);
  if (!p) return null;

  const change = (next: Placed[], select: number | null) => { setPlaced(next); setAt(select); setAnswer(null); setTold(false); };
  const put = (k: number) => {
    const where = at === null ? placed.length : at + 1;
    const above = where > 0 ? placed[where - 1] : undefined;
    const depth = above ? nextDepth(p.pieces[above.k], above.depth) : nextDepth(p.before, 0);
    change([...placed.slice(0, where), { k, depth }, ...placed.slice(where)], where);
  };
  const shift = (i: number, by: number) => change(placed.map((x, j) => (j === i ? { ...x, depth: Math.max(0, x.depth + by) } : x)), i);
  const move = (i: number, by: number) => { const next = moved(placed, i, by); if (next !== placed) change(next, i + by); };
  const back = (i: number) => change(placed.filter((_, j) => j !== i), i > 0 ? i - 1 : null);
  const onKey = (e: React.KeyboardEvent, i: number) => {
    const act: Record<string, () => void> = { ArrowUp: () => move(i, -1), ArrowDown: () => move(i, 1), ArrowLeft: () => shift(i, -1), ArrowRight: () => shift(i, 1), Delete: () => back(i) };
    if (act[e.key]) { e.preventDefault(); act[e.key](); }
  };
  const check = async () => {
    setBusy(true);
    try { setAnswer(await api.checkPuzzle(chapter.id, id, placed.map(({ k, depth }) => ({ text: p.pieces[k], depth })), data)); } finally { setBusy(false); }
  };
  const left = p.pieces.map((_, k) => k).filter((k) => !placed.some((x) => x.k === k));
  const passed = answer?.result.passed;

  return (
    <section className="puzzle" aria-label="Rakd össze">
      <h5>Rakd össze!</h5>
      <p>
        Itt vannak egy jó megoldás darabjai, összekeverve. Kattints rájuk abban a sorrendben, ahogy a programban állnak. {p.trap && "Az egyik sor hibás megoldásból való, az maradjon ki. "}
        A behúzást is neked kell eldöntened: az mondja meg, mi tartozik a feltételhez vagy a ciklushoz.
      </p>
      <div className="puzzle-board">
        <div>
          <h6>Darabok</h6>
          {left.length === 0 && <p className="small muted">Minden darab a helyére került.</p>}
          {left.map((k) => <button key={k} className="piece" onClick={() => put(k)}><Code text={p.pieces[k]} /></button>)}
        </div>
        <div>
          <h6>A program</h6>
          {p.before && <CodeLines code={p.before} />}
          {placed.length === 0 && <p className="piece-gap">ide kerülnek a darabok</p>}
          {placed.map(({ k, depth }, i) => (
            <div key={k} className={`piece-row ${at === i ? "on" : ""} ${told && answer && !passed ? (i < answer.right ? "right" : i === answer.right ? "off" : "") : ""}`}>
              <button className="piece" ref={(el) => { if (at === i) el?.focus({ preventScroll: true }); }} aria-pressed={at === i} onClick={() => setAt(at === i ? null : i)} onKeyDown={(e) => onKey(e, i)}><Code text={deepen(p.pieces[k], depth)} /></button>
              {at === i && (
                <span className="btn-row">
                  <button className="btn quiet small" onClick={() => move(i, -1)} disabled={i === 0} aria-label="Feljebb">↑</button>
                  <button className="btn quiet small" onClick={() => move(i, 1)} disabled={i === placed.length - 1} aria-label="Lejjebb">↓</button>
                  <button className="btn quiet small" onClick={() => shift(i, -1)} disabled={depth === 0} aria-label="Kijjebb">⇤</button>
                  <button className="btn quiet small" onClick={() => shift(i, 1)} aria-label="Beljebb">⇥</button>
                  <button className="btn quiet small" onClick={() => back(i)}>kiveszem</button>
                </span>
              )}
            </div>
          ))}
          {p.after && <CodeLines code={p.after} />}
        </div>
      </div>
      <p className="small muted">A kijelölt darabot a nyílbillentyűkkel is mozgathatod; az új darab mindig a kijelölt alá kerül.</p>
      <div className="btn-row">
        <button className="btn primary" onClick={check} disabled={busy || placed.length < 2}><IconCheck /> {busy ? "Ellenőrzés…" : "Jó így?"}</button>
        {answer && !passed && !told && <button className="btn quiet" onClick={() => setTold(true)}>Meddig jó?</button>}
      </div>
      {answer && <CheckList r={answer.result} />}
      {told && answer && !passed && (
        <p className="diagnosis">
          {answer.right === 0 ? "Már az első darab más, mint a mintában." : answer.right === placed.length ? "Eddig minden a helyén van, de még hiányzik belőle." : `Az első ${answer.right} darab a helyén van. A következőt nézd meg: jó sor, jó helyen, jó behúzással?`}
        </p>
      )}
      {passed && <p className="diagnosis good">Összeállt. A feladat akkor a tiéd, ha a szerkesztőben magad is megírod: takard el ezt, és írd le fejből, a saját szavaiddal végiggondolva.</p>}
    </section>
  );
}
